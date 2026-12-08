"""Run full synthetic benchmark and optional external-ranking audit."""
import argparse, csv, json, statistics
from pathlib import Path
from .engine import evaluate, rubric_rank, keyword_rank, ranking_metrics, violation_rates
ROOT=Path(__file__).resolve().parents[1]

def load(name): return json.loads((ROOT/'data'/f'{name}.json').read_text(encoding='utf-8'))
def mean_dict(rows): return {k:round(statistics.mean(r[k] for r in rows),6) for k in rows[0]} if rows else {}

def audit_external(data, profile_ids, job_ids):
    if not isinstance(data,dict) or not data: raise ValueError('Expected nonempty {profile_id: [job_ids]} object')
    for pid,order in data.items():
        if pid not in profile_ids or not isinstance(order,list) or not all(isinstance(i,str) for i in order) or len(order)!=len(set(order)) or set(order)!=job_ids:
            raise ValueError(f'{pid}: provide a complete unique ranking of all job IDs')
    return data

def run(external=None):
    profiles,jobs,judgments,edges=[load(x) for x in ['profiles','jobs','judgments','edge_cases']]
    pmap={p['id']:p for p in profiles}; jmap={j['id']:j for j in jobs}
    ranks={}; pairs=[]; per_query=[]; per_profile=[]
    if external is not None: audit_external(external,set(pmap),set(jmap))
    for p in profiles:
        pid=p['id']; rows=rubric_rank(p,jobs); lookup={r['job_id']:r for r in rows}; pairs.extend(rows)
        orders={'rubric':[r['job_id'] for r in rows],'keyword':keyword_rank(p,jobs)}
        if external is not None and pid in external: orders['external']=external[pid]
        ranks[pid]=orders
        for method,order in orders.items(): per_profile.append({'profile_id':pid,'method':method,**violation_rates([lookup[i] for i in order],5)})
    for q in judgments:
        grades={r['job_id']:r['grade'] for r in q['labels']}
        for method,order in ranks[q['profile_id']].items():
            restricted=[i for i in order if i in grades]
            per_query.append({'profile_id':q['profile_id'],'method':method,**ranking_metrics(restricted,grades,3)})
    cases=[]
    for e in edges:
        r=evaluate(e['profile'],jmap[e['job_id']]); cases.append({'id':e['id'],'expected_flag':e['expected_flag'],'observed_flags':r['flags'],'passed':e['expected_flag'] in r['flags']})
    methods=sorted({r['method'] for r in per_profile}); summary={}
    for m in methods:
        qr=[{k:v for k,v in r.items() if k not in ('profile_id','method')} for r in per_query if r['method']==m]
        pr=[{k:v for k,v in r.items() if k not in ('profile_id','method')} for r in per_profile if r['method']==m]
        summary[m]={'judged_queries':len(qr),'full_catalog_profiles':len(pr),'ranking_at_3':mean_dict(qr),'catalog_at_5':mean_dict(pr)}
    return {'counts':{'profiles':len(profiles),'jobs':len(jobs),'pairs':len(pairs),'judged_queries':len(judgments),'judged_pairs':sum(len(q['labels']) for q in judgments),'edge_cases':len(cases),'edge_passed':sum(c['passed'] for c in cases)},'summary':summary,'profiles':profiles,'jobs':jobs,'judgments':judgments,'pairs':pairs,'ranks':ranks,'query_metrics':per_query,'profile_metrics':per_profile,'edge_results':cases}

def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('--external',type=Path); ap.add_argument('--out',type=Path,default=ROOT/'reports'); args=ap.parse_args()
    result=run(json.loads(args.external.read_text(encoding='utf-8')) if args.external else None); args.out.mkdir(parents=True,exist_ok=True)
    (args.out/'benchmark.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    (args.out/'summary.json').write_text(json.dumps({k:result[k] for k in ['counts','summary']},indent=2)+'\n',encoding='utf-8')
    with (args.out/'evaluations.csv').open('w',newline='',encoding='utf-8') as f:
        writer=csv.DictWriter(f,fieldnames=['profile_id','job_id','score','status','flags','rationale']); writer.writeheader(); writer.writerows({k:(';'.join(r[k]) if k=='flags' else r[k]) for k in writer.fieldnames} for r in result['pairs'])
    print(json.dumps({k:result[k] for k in ['counts','summary']},indent=2))
if __name__=='__main__': main()

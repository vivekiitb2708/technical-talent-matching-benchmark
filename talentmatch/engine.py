"""Deterministic rubric. Evidence status is distinct from skill absence."""
from collections import Counter
from math import log2

WEIGHTS = {'technical': 35, 'seniority': 25, 'domain': 15, 'portfolio': 15, 'preferred': 10}
VALID_EVIDENCE = {'supported', 'claimed', 'not_documented'}
LEVELS = {'junior': 0, 'mid': 1, 'senior': 2}

def validate_profile(p):
    if not isinstance(p.get('id'), str) or not p['id'] or not isinstance(p.get('domain'), str):
        raise ValueError('Profile requires id and domain')
    years = p.get('years')
    if years is not None and (isinstance(years, bool) or not isinstance(years, (int, float)) or not 0 <= years <= 60):
        raise ValueError('Years must be a nonnegative number <= 60 or null')
    if p.get('level') not in LEVELS or (p.get('target_level') is not None and p['target_level'] not in LEVELS):
        raise ValueError('Unknown profile level')
    if not isinstance(p.get('skills'), dict) or any(v not in VALID_EVIDENCE for v in p['skills'].values()):
        raise ValueError('Invalid skill evidence status')
    if not isinstance(p.get('portfolio'), list) or not all(isinstance(x, str) for x in p['portfolio']):
        raise ValueError('Portfolio must be a list of strings')
    if not isinstance(p.get('leadership'), bool):
        raise ValueError('Leadership must be boolean')

def validate_job(j):
    if not isinstance(j.get('id'), str) or not j['id'] or not isinstance(j.get('domain'), str) or j.get('level') not in LEVELS:
        raise ValueError('Invalid job identity or level')
    y = j.get('min_years')
    if isinstance(y, bool) or not isinstance(y, (int, float)) or not 0 <= y <= 60:
        raise ValueError('Invalid minimum years')
    for key in ('required', 'preferred'):
        if not isinstance(j.get(key), list) or any(not isinstance(s, str) or not s for s in j[key]) or len(set(j[key])) != len(j[key]):
            raise ValueError('Invalid skill requirements')
    if not j['required'] or set(j['required']) & set(j['preferred']):
        raise ValueError('Required skills must be nonempty and disjoint from preferred')
    if not isinstance(j.get('requires_leadership'), bool):
        raise ValueError('Leadership requirement must be boolean')

def evidence(p, s):
    return p['skills'].get(s, 'not_documented')

def fraction(skills, p):
    return sum({'supported': 1, 'claimed': .35, 'not_documented': 0}[evidence(p,s)] for s in skills)/len(skills) if skills else 1

def evaluate(p, j):
    validate_profile(p); validate_job(j)
    required = {s:evidence(p,s) for s in j['required']}
    supported = [s for s,v in required.items() if v == 'supported']
    claimed = [s for s,v in required.items() if v == 'claimed']
    undocumented = [s for s,v in required.items() if v == 'not_documented']
    flags = []
    if claimed: flags.append('required_skill_unverified')
    if undocumented: flags.append('required_skill_not_documented')
    if p['years'] is None: flags.append('experience_unknown')
    elif p['years'] < j['min_years']: flags.append('experience_below_minimum')
    if j['requires_leadership'] and not p['leadership']: flags.append('leadership_not_documented')
    if LEVELS[p['level']] < LEVELS[j['level']]: flags.append('seniority_below_target')
    ratio = .4 if p['years'] is None else min(1, p['years']/j['min_years']) if j['min_years'] else 1
    target = p.get('target_level')
    level_fit = max(0, 1 - .5*abs(LEVELS[j['level']]-LEVELS[target])) if target is not None else max(0, 1 - .5*max(0, LEVELS[j['level']]-LEVELS[p['level']]))
    # Portfolio credit is deliberately capped and only for the matching domain.
    parts = {'technical':fraction(j['required'],p), 'seniority':.6*ratio+.4*level_fit,
             'domain':1 if p['domain']==j['domain'] else 0,
             'portfolio':min(1,len(p['portfolio'])/2) if p['domain']==j['domain'] else 0,
             'preferred':fraction(j['preferred'],p)}
    components = {k:round(parts[k]*w,2) for k,w in WEIGHTS.items()}
    score = round(sum(components.values()),2)
    if 'experience_below_minimum' in flags: status = 'documented_gap'
    elif flags: status = 'needs_review'
    else: status = 'meets_documented_requirements'
    sentences = [f"Supported required skills: {', '.join(supported) or 'none'}."]
    if claimed: sentences.append(f"Claimed but unverified: {', '.join(claimed)}.")
    if undocumented: sentences.append(f"Not documented: {', '.join(undocumented)}; absence of evidence is not proof of inability.")
    if p['years'] is None: sentences.append('Experience duration is unknown.')
    elif p['years'] < j['min_years']: sentences.append(f"Documented experience ({p['years']} years) is below the stated minimum ({j['min_years']}).")
    else: sentences.append('Documented experience meets the stated minimum.')
    if 'leadership_not_documented' in flags: sentences.append('Leadership evidence needs review.')
    if 'seniority_below_target' in flags: sentences.append('Profile seniority is below the target level.')
    if target is not None: sentences.append(f"Stated target level: {target}; role level: {j['level']}.")
    sentences.append('Same domain.' if p['domain']==j['domain'] else 'Different domain; transferable skills require review.')
    return {'profile_id':p['id'],'job_id':j['id'],'score':score,'components':components,'status':status,'flags':flags,'required_evidence':required,'rationale':' '.join(sentences)}

STATUS_ORDER = {'meets_documented_requirements':0, 'needs_review':1, 'documented_gap':2}
def rubric_rank(p, jobs):
    results = [evaluate(p,j) for j in jobs]
    return sorted(results, key=lambda x:(STATUS_ORDER[x['status']],-x['score'],x['job_id']))

def keyword_rank(p, jobs):
    """Intentionally limited simulated recommender: ignores evidence, seniority and constraints."""
    def key(j):
        overlap = sum(evidence(p,s)!='not_documented' for s in j['required'])
        preferred = sum(evidence(p,s)!='not_documented' for s in j['preferred'])
        return (-overlap/len(j['required']),-preferred,j['id'])
    return [j['id'] for j in sorted(jobs,key=key)]

def ranking_metrics(order, grades, k=5):
    if k <= 0 or len(order)!=len(set(order)): raise ValueError('Invalid k or duplicate ranking')
    if any(v not in (0,1,2,3) for v in grades.values()): raise ValueError('Grades must be 0..3')
    if set(order)!=set(grades): raise ValueError('Ranking must contain exactly the judged pool')
    top = order[:k]; rel = {i for i,g in grades.items() if g>=2}
    hits = sum(i in rel for i in top)
    dcg = sum((2**grades[i]-1)/log2(n+2) for n,i in enumerate(top))
    ideal = sorted(grades.values(),reverse=True)[:k]
    idcg = sum((2**g-1)/log2(n+2) for n,g in enumerate(ideal))
    return {'precision':hits/len(top) if top else 0,'recall':hits/len(rel) if rel else 0,'ndcg':dcg/idcg if idcg else 0,'mrr':next((1/(n+1) for n,i in enumerate(top) if i in rel),0)}

def violation_rates(results, k=5):
    top = results[:k]; n=len(top)
    count=Counter(f for row in top for f in row['flags'])
    return {'required_evidence_gap_rate':sum(any(f.startswith('required_skill') for f in r['flags']) for r in top)/n if n else 0,
            'experience_below_minimum_rate':count['experience_below_minimum']/n if n else 0,
            'seniority_gap_rate':count['seniority_below_target']/n if n else 0,
            'review_or_gap_rate':sum(r['status']!='meets_documented_requirements' for r in top)/n if n else 0}

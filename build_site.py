"""Build a self-contained offline dashboard in docs/index.html."""
from pathlib import Path
import json
from talentmatch.benchmark import run
ROOT=Path(__file__).resolve().parent
payload=json.dumps(run(),separators=(',',':'),ensure_ascii=False).replace('<','\\u003c')
page=(ROOT/'website/template.html').read_text(encoding='utf-8').replace('__BENCHMARK_DATA__',payload)
(ROOT/'docs').mkdir(exist_ok=True)
(ROOT/'docs/index.html').write_text(page,encoding='utf-8')
(ROOT/'docs/web').mkdir(exist_ok=True)
(ROOT/'docs/web/index.html').write_text(page,encoding='utf-8')
(ROOT/'index.html').write_text(page,encoding='utf-8')
(ROOT/'web').mkdir(exist_ok=True)
(ROOT/'web/index.html').write_text(page,encoding='utf-8')
(ROOT/'docs/.nojekyll').touch()
print('Built docs/index.html')

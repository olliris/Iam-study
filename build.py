"""Rebuild index.html from index.template.html and iam_study.json (escapes closing script tags): python build.py"""
import json, pathlib
here = pathlib.Path(__file__).parent
data = json.dumps(json.loads((here / 'iam_study.json').read_text(encoding='utf8')), ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
html = (here / 'index.template.html').read_text(encoding='utf8').replace('__DATA__', data)
(here / 'index.html').write_text(html, encoding='utf8')
print('index.html', len(html))

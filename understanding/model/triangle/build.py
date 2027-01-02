"""Put the saved data into index.html, so that the page stays one self-contained file.

    python3 build.py          reads notes.json (from sweep.py) and ../../evidence/other-proofs.json
"""
import json
import os
import re

here = os.path.dirname(os.path.abspath(__file__))
page = open(os.path.join(here, 'index.html'), encoding='utf-8').read()
for tag, path in (('notes-data', 'notes.json'), ('shelf-data', '../../evidence/other-proofs.json')):
    data = json.load(open(os.path.join(here, path), encoding='utf-8'))
    text = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    page, n = re.subn(r'(<script type="application/json" id="%s">).*?(</script>)' % tag, lambda m: m[1] + text + m[2], page, flags=re.S)
    assert n == 1, tag
open(os.path.join(here, 'index.html'), 'w', encoding='utf-8').write(page)
print('index.html is', len(page.encode()) // 1024, 'KB')

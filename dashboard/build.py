#!/usr/bin/env python3
"""Build a public, dependency-free research catalog from admitted wiki papers only."""
from pathlib import Path
import json
import hashlib
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
HERE = ROOT / 'dashboard'
SITE = HERE / 'site'
DIST = HERE / 'dist'
REPO = 'https://github.com/DrSquare/ReflectiveLoop'
BASE = REPO + '/blob/main/'
OUTPUT_FILES = {'index.html','style.css','app.js','papers.js','_headers'}

def plain(s):
    s = re.sub(r'\[\[([^\]]+)\]\]', lambda m: m.group(1).split('|')[-1].split('/')[-1].replace('-', ' '), s)
    s = re.sub(r'\[([^\]]+)\]\([^\n)]*\)', r'\1', s)
    s = re.sub(r'\*\*|__|\x60', '', s)
    return s.strip()

def frontmatter(text):
    match = re.match(r'^---\s*\n(.*?)\n---\s*\n', text, re.S)
    if not match:
        raise ValueError('missing frontmatter')
    fields = {}
    for line in match[1].splitlines():
        if ':' not in line:
            continue
        k, v = line.split(':', 1)
        v = v.strip()
        try: fields[k] = json.loads(v)
        except (ValueError, TypeError): fields[k] = v.strip('"\'')
    return fields

def sections(text):
    parts = re.split(r'^## (.+?)\s*\n', text, flags=re.M)
    return {parts[i].strip(): parts[i+1].strip() for i in range(1,len(parts)-1,2)}

def lines(text):
    # Retain paragraph boundaries and list/table information as literal text.
    # Browser constructs all elements using textContent, never inserts raw Markdown HTML.
    return [plain(x) for x in re.split(r'\n\s*\n',text) if plain(x)]

def source_item(record, taxonomy, topic_ids):
    stem = record['stem']
    if not re.fullmatch(r'[a-z0-9-]+', stem):
        raise ValueError(f'invalid stem {stem}')
    # Only manifest-authorized public paper, source, wiki paths are read.
    pdf = ROOT / 'papers' / (stem + '.pdf')
    src = ROOT / 'sources' / (stem + '.md')
    wiki = ROOT / 'wiki' / 'self-improving-agents' / (stem + '.md')
    if any(not f.is_file() or f.is_symlink() for f in (pdf, src, wiki)):
        raise ValueError(f'incomplete or symlinked admitted paper {stem}')
    if record['pdf_path'] != pdf.relative_to(ROOT).as_posix():
        raise ValueError(f'bad PDF path {stem}')
    pdf_bytes = pdf.read_bytes()
    if len(pdf_bytes) != record['bytes'] or not pdf_bytes.startswith(b'%PDF-') or hashlib.sha256(pdf_bytes).hexdigest() != record['sha256']:
        raise ValueError(f'actual PDF hash/bytes mismatch {stem}')
    wt = wiki.read_text(encoding='utf-8'); st = src.read_text(encoding='utf-8')
    fm, sfm = frontmatter(wt), frontmatter(st)
    if fm.get('source_format') != 'pdf' or sfm.get('source_format') != 'pdf':
        raise ValueError(f'non-PDF notes {stem}')
    if fm.get('pdf_sha256') != record['sha256'] or sfm.get('pdf_sha256') != record['sha256']:
        raise ValueError(f'wiki/pdf hash mismatch {stem}')
    ws, ss = sections(wt), sections(st)
    summary = lines(ws['Summary'])[0]
    detail = {}
    for name, wkey, skey in [
        ('Contributions','Key Contributions','2. Key Contributions'),
        ('Method','Methodology and Architecture','3. Methodology and Architecture'),
        ('Results','Results','4. Key Results and Benchmarks'),
        ('Limitations','Limitations','5. Limitations and Future Work')]:
        part = ws.get(wkey) or ss.get(skey)
        if not part:
            raise ValueError(f'{stem} missing {name}')
        detail[name] = lines(part)
    label = taxonomy.get(stem, {'topic':'unclassified','mode':'unknown','tags':[]})
    if label['topic'] not in topic_ids or label['mode'] not in ('frozen','trained','mixed','unknown'):
        raise ValueError(f'bad taxonomy {stem}')
    if not re.fullmatch(r'\d{4}\.\d{4,5}v\d+',record['arxiv_version']):
        raise ValueError(f'invalid arXiv version {stem}')
    if record['url'] != 'https://arxiv.org/pdf/'+record['arxiv_version']:
        raise ValueError(f'unexpected PDF URL {stem}')
    return {'id':stem,'title':fm['title'],'authors':sfm.get('authors',fm.get('authors','')),
            'year':int(fm['year']),'version':record['arxiv_version'],'pages':record['pages'],
            'retrieved':record['retrieved_date'],'summary':summary,'detail':detail,
            'topic':label['topic'],'mode':label['mode'],'tags':label['tags'],
            'pdf':record['url'],'wiki':BASE+wiki.relative_to(ROOT).as_posix(),
            'source':BASE+src.relative_to(ROOT).as_posix()}

def check_dist(path, complete=False):
    # Never publish stale/unexpected files or follow a symlink to another tree.
    if path.is_symlink() or (path.exists() and not path.is_dir()):
        raise ValueError(f'invalid dashboard output directory: {path}')
    if not path.exists():
        if complete:
            raise ValueError('missing dashboard output directory')
        return
    entries = list(path.iterdir())
    actual = {entry.name for entry in entries}
    if actual - OUTPUT_FILES or any(entry.is_symlink() or not entry.is_file() for entry in entries):
        raise ValueError(f'unexpected dashboard output; refusing to publish: {sorted(actual - OUTPUT_FILES)}')
    if complete and actual != OUTPUT_FILES:
        raise ValueError(f'incomplete dashboard output: {sorted(OUTPUT_FILES - actual)}')

def main():
    check_dist(DIST)
    manifest = json.loads((ROOT/'papers/manifest.json').read_text(encoding='utf-8'))['papers']
    taxonomy = json.loads((HERE/'topics.json').read_text(encoding='utf-8'))
    topics = taxonomy['topics']; tids = {t['id'] for t in topics}
    if len(tids) != len(topics) or 'unclassified' not in tids:
        raise ValueError('taxonomy must have unique IDs and fallback')
    ids = [m['stem'] for m in manifest]
    if len(ids) != len(set(ids)):
        raise ValueError('duplicate papers')
    stale = set(taxonomy['papers']) - set(ids)
    if stale:
        raise ValueError(f'taxonomy references missing papers: {stale}')
    papers = [source_item(r,taxonomy['papers'],tids) for r in manifest]
    papers.sort(key=lambda p: (p['retrieved'],p['version']),reverse=True)
    payload = {'papers':papers,'topics':topics,'lastRetrieved':max(p['retrieved'] for p in papers),
               'repo':REPO,'taxonomyVersion':taxonomy['version']}
    DIST.mkdir(exist_ok=True)
    for name in ('index.html','style.css','app.js','_headers'):
        shutil.copyfile(SITE/name,DIST/name)
    # External JavaScript works from file:// and hosted, without fetch/CORS.
    (DIST/'papers.js').write_text('window.REFLECTIVE_DATA = '+json.dumps(payload,ensure_ascii=True,separators=(',',':'))+';\n',encoding='utf-8')
    check_dist(DIST, complete=True)
    print(f"Built {len(papers)} admitted papers; {sum(p['topic']=='unclassified' for p in papers)} awaiting classification.")
    print('Published files:',', '.join(p.name for p in sorted(DIST.iterdir())))

if __name__ == '__main__':
    main()

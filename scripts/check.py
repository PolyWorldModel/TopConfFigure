"""Validate source, artwork, translations, generated files and a release manifest."""
import argparse
import hashlib
import json
import os
import re
from pathlib import Path
from urllib.parse import urlparse
from build import ROOT, LANGS, VENUES, SOURCE, load, views, store

REVIEW = 'scripts/review-lock.json'
STATIC = {
    'AGENT_GUIDE.md','scripts/agent.py','scripts/test_agent.py',
    '.gitattributes','.gitignore','.github/workflows/check.yml','CITATION.cff',
    'LICENSE','index.html','prompts.md','docs/banner.svg','docs/encoder.svg','docs/exploration.svg','docs/accuracy.svg','docs/USAGE.md',
    'docs/CURATION.md','docs/IMAGE_RIGHTS.md','scripts/exclusion-hashes.json',
    'scripts/build.py','scripts/check.py','scripts/test_gate.py',
    'data/interface.json','data/readme.json', SOURCE, REVIEW
}
def require(ok, why):
    if not ok:
        raise ValueError(why)

def digest(data):
    return hashlib.sha256(data).hexdigest()

def lock(records):
    return {d['id']:digest(json.dumps(d,sort_keys=True,ensure_ascii=False).encode()) for d in records}

def inspect_text(text, where):
    patterns = [
        r'(?i)(?:[a-z]:[\\/](?:Users|Applications|Documents|CodexFiles)[\\/]|file:/{2}|/(?:Users|home)/[^/\s]+/)',
        r'(?i)BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY|gh[pousr]_[a-zA-Z0-9]{25,}|github_pat_[\w]{25,}|sk-[A-Za-z0-9_-]{28,}',
        r'(?i)\.ssh[/\\]|\.env\.local',
        r'(?i)https?://(?:localhost|127\.0\.0\.1)(?:[/:]|$)',
    ]
    for pattern in patterns:
        require(not re.search(pattern,text),'private material '+where)

def inspect_source(items, ui, denied, reviewed=None):
    seen=set()
    images=set()
    prompts=set()
    featured=set()
    require(set(ui)==set(LANGS),'interface languages')
    for lang,labels in ui.items():
        require(labels.keys()==ui['en'].keys() and labels['terms'].keys()==ui['en']['terms'].keys(),'incomplete UI '+lang)
        require(all(labels.values()) and all(labels['terms'].values()),'empty label '+lang)
    for d in items:
        k=d['id']
        require(re.fullmatch('[a-z0-9-]+',k) and k not in seen,'duplicate or invalid ID')
        seen.add(k)
        for field in ('id','sha256'):
            require(digest(d[field].encode()) not in denied,'excluded item')
        require(d['sha256'] not in images,'duplicate image')
        images.add(d['sha256'])
        require(d['image'].startswith('gallery/') and Path(d['image']).stem==k and re.fullmatch(r'gallery/[\w/-]+\.png',d['image']),'image mapping '+k)
        require(d['venue'] in VENUES and d['year'] in range(2024,2027) and d['pdfPage']>0,'venue, date or page '+k)
        require(d['layout'] in ('square','wide','landscape','portrait') and d['category'] in ui['en']['terms'],'facets '+k)
        require(d['rank'] in ('Oral','Poster','Highlight','Spotlight','Special'),'rank '+k)
        require(d['license']=='CC-BY-4.0' and all(d[s].strip() for s in ('authors','title','paper','conference','rightsEvidence','reference')),'attribution '+k)
        hosts={'arXiv':'arxiv.org','PMLR':'proceedings.mlr.press','ACL':'aclanthology.org'}
        host=hosts[d['version']]
        require(urlparse(d['paper']).hostname==host and urlparse(d['rightsEvidence']).hostname==host,'source policy '+k)
        for link in ('paper','pdf','conference','rightsEvidence'):
            if link=='pdf' and not d[link]:continue
            u=urlparse(d[link])
            require(u.scheme=='https' and u.hostname in set(hosts.values())|{'iclr.cc','icml.cc','neurips.cc','cvpr.thecvf.com'} and not u.username,'unexpected URL '+k)
        require(re.fullmatch('[a-f0-9]{64}',d['sourcePdfSha256']),'PDF digest '+k)
        if d['featured']:
            featured.add((d['venue'],d['year']))
        require(set(d['content'])==(set(LANGS) if d['featured'] else {'zh-CN'}),'language coverage '+k)
        for lang,c in d['content'].items():
            for field in ('heading','analysis','draw','revise'):
                val=c[field].strip()
                require(val and (field=='heading' or len(val)>25),'missing copy '+k)
                rx={'ko':'[가-힣]','en':'[a-zA-Z]','ja':'[ぁ-ヿ]','zh-CN':'[一-鿿]'}[lang]
                require(re.search(rx,val),'unexpected language '+k+' '+lang+' '+field)
                if field in ('draw','revise'):
                    require(val not in prompts,'duplicate prompt '+k)
                    prompts.add(val)
    require(featured=={(v,y) for v in VENUES[:4] for y in range(2024,2027)},'featured coverage')
    if reviewed is not None:
        require(reviewed==lock(items),'changed binding or unreviewed content')

def inspect_png(path,expected):
    require(path.is_file() and not path.is_symlink(),'missing image '+path.name)
    b=path.read_bytes()
    require(b.startswith(b'\x89PNG\r\n\x1a\n') and b.endswith(b'IEND\xaeB'+bytes([96])+b'\x82') and digest(b)==expected,'invalid or swapped image '+path.name)

def compare(expected,actual,name):
    require(actual==expected.rstrip()+'\n','generated content differs '+name)

def link_check(name,text,names):
    for href in re.findall(r'\]\(([^)]+)\)',text):
        if href.startswith('https://'):continue
        if href.startswith('#'):
            require('id="'+href[1:]+'"' in text,'bad anchor '+name)
            continue
        target=os.path.normpath(os.path.join(os.path.dirname(name),href)).replace('\\','/')
        require(target in names,'missing link '+name+' '+target)

def inventory(expected,actual):
    require(expected==actual,'unlisted or missing files '+str(sorted(actual^expected)[:6]))

def check(record=False):
    from agent import inspect_svg
    illustrations = {
        'encoder': ('4cd4393b8f9922bdf40d7a29111a7b33e7c9a73e5ea48f01efd8ff55cc4f62a7', ['Input image', 'Local detail', 'Global context', 'Spatial feature map']),
        'exploration': ('20d8ab77d7766896081fa77b638df34f1c638b388cc5a628b8220071481c62f6', ['(a) Local occupancy grids', '(b) Registered observations', '(c) Frontier assignment']),
        'accuracy': ('ee40aab36e6144012d264749baa48c8aa2bbc1771786c9c2a54fd1fe225468a9', ['Accuracy (%)', 'Proposed', 'Baseline']),
    }
    for name,(expected,labels) in illustrations.items():
        inspected=inspect_svg(ROOT/f'docs/{name}.svg',labels)
        require(inspected['artifact_sha256']==expected,'README illustration changed since visual review: '+name)
    check_terms((ROOT/"LICENSE").read_text(encoding="utf8"))
    items=load(SOURCE)
    denied=set(load('scripts/exclusion-hashes.json'))
    require(len(denied)>=646,'missing exclusion fingerprints')
    ui=load('data/interface.json')
    inspect_source(items,ui,denied,None if record else load(REVIEW))
    generated=dict(views(items))
    names=STATIC|set(generated)|{d['image'] for d in items}
    actual={p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*')
            if (p.is_file() or p.is_symlink()) and '.git' not in p.relative_to(ROOT).parts and '__pycache__' not in p.parts}
    inventory(names,actual|({REVIEW} if record else set()))
    for d in items:inspect_png(ROOT/d['image'],d['sha256'])
    for name in sorted(names):
        if name.endswith('.png') or (record and name==REVIEW):continue
        require(not (ROOT/name).is_symlink(),'symlink '+name)
        text=(ROOT/name).read_text(encoding='utf8')
        inspect_text(text,name)
        if name in generated:compare(generated[name],text,name)
        if name.endswith('.md'):link_check(name,text,names)
    if record:store(REVIEW,json.dumps(lock(items),indent=2,sort_keys=True))
    print(f'PASS: {len(items)} images, {sum(len(d["content"]) for d in items)} localized entries, {len(names)} files.')
    return names

def manifest(names):
    return ''.join(digest((ROOT/name).read_bytes())+'  '+name+'\n' for name in sorted(names))

def check_terms(text):
    require(digest(text.replace("\r\n","\n").encode()) == "a94fc73902688cc8d6b69b0e508f01e181529957cbe424e5d87c0f38af25aded",
            "license terms differ from the approved version")

def release_gate(names, approval):
    check_terms((ROOT/'LICENSE').read_text(encoding='utf8'))
    require(approval and approval.is_file(),'approval not supplied')
    require(not approval.resolve().is_relative_to(ROOT.resolve()),'keep approvals outside the repository')
    a=json.loads(approval.read_text(encoding='utf8'))
    require(a.get('manifest_sha256')==digest(manifest(names).encode()) and a.get('public_release_approved') is True,'approval missing or stale')
    print('Local checks passed. Confirm author authorization independently. No publication performed.')

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    mode=ap.add_mutually_exclusive_group()
    mode.add_argument('--record-review',action='store_true')
    mode.add_argument('--release',action='store_true')
    ap.add_argument('--approval',type=Path)
    args=ap.parse_args()
    names=check(args.record_review)
    if args.release:release_gate(names,args.approval)


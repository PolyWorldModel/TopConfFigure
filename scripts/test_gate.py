"""Destructive cases use temporary fixtures or in-memory copies only."""
import copy
from agent import DETAIL_LOCKS
from build import md
from check import *

items=load(SOURCE)
ui=load('data/interface.json')
denied=set(load('scripts/exclusion-hashes.json'))
review=load(REVIEW)
sample=items[:len(FEATURED)]+[next(d for d in items if not d['featured'])]

def reject(name,reason,func,*args):
    try:
        func(*args)
    except ValueError as e:
        require(reason in str(e),f'unexpected failure for {name}: {e}')
        print('REJECT',name)
    else:
        raise RuntimeError('bad input accepted: '+name)

def change(name,reason,edit):
    x=copy.deepcopy(sample)
    edit(x)
    inspect=lock(sample)
    reject(name,reason,inspect_source,x,ui,denied,inspect)

def full_fixture(item,sha):
    crop=item.get('detailCrop',item)
    main=copy.deepcopy(crop)
    key=item['id']
    main.update(detailCrop=crop,sha256=sha,image=f"gallery/{crop['year']}/{crop['venue']}/full/{key}.png")
    for field in ('analysis','draw','revise'):
        main['content']['zh-CN'][field]='完整图测试 '+main['content']['zh-CN'][field]
    return main

def paired_images():
    pairs=[full_fixture(d,digest(d['id'].encode())) for d in items if d['id'] in DETAIL_LOCKS]
    require(len(pairs)==2,'missing reviewed figures')
    inspect_source(sample+pairs,ui,denied,lock(sample+pairs))
    for main in pairs:
        crop=main['detailCrop']
        inspect_png(ROOT/crop['image'],crop['sha256'])
        page=md(main,'../../')
        require(main['image'] in page and crop['image'] in page,'missing detail link')
    full=pairs[0]
    old=full['detailCrop']
    for name,reason,edit in [
        ('changed detail text','changed detail',lambda d:d['detailCrop']['content']['zh-CN'].update(draw='changed')),
        ('changed detail hash','changed detail',lambda d:d['detailCrop'].update(sha256='0'*64)),
        ('changed detail path','changed detail',lambda d:d['detailCrop'].update(image=d['image'])),
        ('wrong detail ID','changed detail',lambda d:d.update(detailCrop=pairs[1]['detailCrop'])),
        ('unauthorized detail','Unapproved',lambda d:d.update(id='other')),
        ('removed detail','Missing original',lambda d:d.pop('detailCrop')),
        ('changed PDF','Mismatched detail',lambda d:d.update(sourcePdfSha256='f'*64)),
        ('changed page','Mismatched detail',lambda d:d.update(pdfPage=2)),
        ('changed figure','Mismatched detail',lambda d:d.update(reference='Figure 2')),
        ('reused crop path','Invalid full',lambda d:d.update(image=old['image'])),
        ('reused crop PNG','Invalid full',lambda d:d.update(sha256=old['sha256'])),
        ('reused crop prompts','full figure guidance',lambda d:d.update(content=old['content'])),
    ]:
        d=copy.deepcopy(full)
        edit(d)
        reject(name,reason,inspect_source,sample+[d],ui,denied)
    reject('excluded detail','excluded item',inspect_source,sample+pairs,ui,denied|{digest(old['sha256'].encode())})
    duplicate=dict(sample[-1],sourcePdfSha256=old['sourcePdfSha256'],reference=old['reference'])
    reject('duplicate full figure','duplicate PDF figure',inspect_source,sample[:-1]+pairs+[duplicate],ui,denied)
    print('PASS full figure and original crop fixtures')

def expanded_views():
    # Offline fixtures exercise mixed legacy pages and new source combinations.
    required={'99783f72006d','2caf2fbc231e','3309807182a5','layers'}
    subset=[d for d in items if d['featured'] or d['id'] in required]
    extra=[d for d in items if not d['featured'] and d['id'] not in required and d['id'] not in DETAIL_LOCKS and d['image'].count('/')==3]
    for i,(v,y,r,version,host,conference,evidence) in enumerate([
        ('AAAI',2027,'Paper','arXiv','arxiv.org','ojs.aaai.org','arxiv.org'),
        ('ACL',2023,'Findings','ACL','aclanthology.org','aclanthology.org','aclanthology.org'),
        ('ACL',2024,'Special','ACL','aclanthology.org','aclanthology.org','aclanthology.org'),
        ('ICLR',2023,'Paper','ICLR Proceedings','proceedings.iclr.cc','openreview.net','openreview.net'),
        ('ICML',2026,'Paper','OpenReview','openreview.net','openreview.net','api2.openreview.net'),
        ('NeurIPS',2025,'Paper','NeurIPS','proceedings.neurips.cc','neurips.cc','proceedings.neurips.cc'),
    ]):
        def url(domain):
            return 'https://'+domain+'/fixture'
        d=dict(extra[i],venue=v,year=y,rank=r,version=version,paper=url(host),pdf=url(host)+'.pdf',
               conference=url(conference),rightsEvidence=url(evidence))
        d['image']=f"gallery/{y}/{v}/{d['id']}.png"
        subset.append(d)
    inspect_source(subset,ui,denied,lock(subset))
    pages=dict(views(subset))
    require('2023–2027' in pages['README.md'] and '[1](browse/AAAI-2027/01.md)' in pages['README.md'],'dynamic coverage')
    require('Findings' in pages['README.md'] and '[2](browse/ACL-2024/01.md)' in pages['README.md'],'mixed collection')
    require('© 2023 Association' in pages['browse/ACL-2023/01.md'],'ACL year')
    require('browse/ACL-2024/01.md' in pages['gallery/layers.md'],'legacy navigation')
    for d in subset:
        require(d['image'] in pages[f"browse/{d['venue']}-{d['year']}/01.md"],'missing in collection '+d['id'])
    print('PASS expanded source and navigation fixtures')

if __name__=='__main__':
    inspect_source(items,ui,denied,review)
    paired_images()
    expanded_views()
    reject('missing PNG','missing image',inspect_png,ROOT/'missing.png',items[0]['sha256'])
    reject('swapped PNG','swapped image',inspect_png,ROOT/items[1]['image'],items[0]['sha256'])
    change('duplicate ID','duplicate or invalid',lambda x:x.append(x[0]))
    change('missing author','attribution',lambda x:x[0].update(authors=''))
    change('missing terms','attribution',lambda x:x[1].update(license=''))
    change('different terms','attribution',lambda x:x[1].update(license='CC-BY-NC-4.0'))
    change('absent evidence','attribution',lambda x:x[0].update(rightsEvidence=''))
    change('unmatched evidence','unexpected URL rightsEvidence',lambda x:x[0].update(rightsEvidence='https://openreview.net/forum'))
    change('unmatched PDF','unexpected URL pdf',lambda x:x[0].update(pdf='https://openreview.net/pdf'))
    change('untrusted record','unexpected URL conference',lambda x:x[0].update(conference='https://iclr.cc.example.org/poster'))
    change('unknown source','source policy',lambda x:x[0].update(version='unknown'))
    change('pre-range year','venue, date or page',lambda x:x[-1].update(year=2022))
    change('post-range year','venue, date or page',lambda x:x[-1].update(year=2028))
    change('wrong Findings venue','rank',lambda x:x[0].update(rank='Findings'))
    change('extra featured item','featured identity',lambda x:x[-1].update(featured=True))
    change('reordered selection','featured order',lambda x:x.reverse())
    change('extra translation','language coverage',lambda x:x[-1]['content'].update(en=x[0]['content']['en']))
    change('missing translation','language coverage',lambda x:x[3]['content'].pop('ko'))
    change('stale translation','changed binding',lambda x:x[5]['content']['ja'].update(heading='以前の翻訳'))
    change('wrong paper pair','changed binding',lambda x:x[7].update(title=x[8]['title']))
    change('repeat prompt','duplicate prompt',lambda x:x[8]['content']['en'].update(draw=x[9]['content']['en']['draw']))
    reject('excluded fingerprint','excluded item',inspect_source,items,ui,denied|{digest(items[0]['sha256'].encode())},review)
    reject('internal file','unlisted',inventory,{'README.md'},{'README.md','private/test.txt'})
    reject('local path','private material',inspect_text,'file'+':'+'///example','test')
    reject('sample credential','private material',inspect_text,'gh'+'p_'+'x'*30,'test')
    reject('stale count','generated content differs',compare,str(len(items)),str(len(items)+1),'test')
    reject('broken link','missing link',link_check,'README.md','[image](absent.png)',set())
    terms=(ROOT/'LICENSE').read_text(encoding='utf8')
    reject('changed software license','license terms differ',check_terms,terms.replace('MIT','unconfirmed'))
    reject('missing content license','license terms differ',check_terms,terms.replace('CC BY 4.0',''))
    reject('missing source terms','license terms differ',check_terms,terms.replace('Each item remains subject','Removed'))
    reject('no public release approval','approval not supplied',release_gate,set(),None)

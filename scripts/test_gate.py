"""Destructive cases use temporary fixtures or in-memory copies only."""
import copy
from check import *

items=load(SOURCE)
ui=load('data/interface.json')
denied=set(load('scripts/exclusion-hashes.json'))
review=load(REVIEW)

def reject(name,reason,func,*args):
    try:
        func(*args)
    except ValueError as e:
        require(reason in str(e),f'unexpected failure for {name}: {e}')
        print('REJECT',name)
    else:
        raise RuntimeError('bad input accepted: '+name)

def change(name,reason,edit):
    x=copy.deepcopy(items[:12])
    edit(x)
    inspect=lock(items[:12])
    reject(name,reason,inspect_source,x,ui,denied,inspect)

if __name__=='__main__':
    inspect_source(items,ui,denied,review)
    reject('missing PNG','missing image',inspect_png,ROOT/'missing.png',items[0]['sha256'])
    reject('swapped PNG','swapped image',inspect_png,ROOT/items[1]['image'],items[0]['sha256'])
    change('duplicate ID','duplicate or invalid',lambda x:x.append(x[0]))
    change('missing author','attribution',lambda x:x[0].update(authors=''))
    change('missing terms','attribution',lambda x:x[1].update(license=''))
    change('missing translation','language coverage',lambda x:x[3]['content'].pop('ko'))
    change('stale translation','changed binding',lambda x:x[5]['content']['ja'].update(heading='以前の翻訳'))
    change('wrong paper pair','changed binding',lambda x:x[7].update(title=x[8]['title']))
    change('repeat prompt','duplicate prompt',lambda x:x[8]['content']['en'].update(draw=x[9]['content']['en']['draw']))
    reject('excluded fingerprint','excluded item',inspect_source,items,ui,denied|{digest(items[0]['sha256'].encode())},review)
    reject('internal file','unlisted',inventory,{'README.md'},{'README.md','private/test.txt'})
    reject('local path','private material',inspect_text,'file'+':'+'///example','test')
    reject('sample credential','private material',inspect_text,'gh'+'p_'+'x'*30,'test')
    reject('stale count','generated content differs',compare,'1851','1852','test')
    reject('broken link','missing link',link_check,'README.md','[image](absent.png)',set())
    terms=(ROOT/'LICENSE').read_text(encoding='utf8')
    reject('changed software license','license terms differ',check_terms,terms.replace('MIT','unconfirmed'))
    reject('missing content license','license terms differ',check_terms,terms.replace('CC BY 4.0',''))
    reject('missing source terms','license terms differ',check_terms,terms.replace('Each item remains subject','Removed'))
    reject('no public release approval','approval not supplied',release_gate,set(),None)

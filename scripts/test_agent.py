"""Offline acceptance tests for the agent's public entry points."""
import json
from argparse import Namespace
from pathlib import Path
import shlex
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import agent

HOME = agent.ROOT
EXAMPLE = 'cf78bce36ddf'


def cli(*args, error=False):
    p = subprocess.run([sys.executable, '-B', str(HOME/'scripts/agent.py'), *args],
                       capture_output=True, encoding='utf-8', cwd=HOME)
    r = json.loads(p.stdout)
    if p.returncode != (2 if error else 0) or (r['status']=='error') != error:
        raise AssertionError((args,p.stderr,r.get('error')))
    return r


class AgentTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.items = agent.load('data/figures.json')
        cls.examples = {d['id']:d for d in cls.items}

    def test_read_only(self):
        desc = cli('describe')
        self.assertEqual(desc, dict(status='ok', **agent.load('agent.json')))
        self.assertTrue((HOME/desc['start']).is_file())
        found, visited = {}, set()
        for key, info in desc['purposes'].items():
            n = 0
            link = info['first']
            while link:
                self.assertNotIn(link,visited)
                visited.add(link)
                page = agent.load(link)
                self.assertEqual(page['paper_defaults'],desc['paper_defaults'])
                self.assertEqual(page['purpose'], key)
                self.assertTrue(1 <= len(page['items']) <= 8)
                for item in page['items']:
                    self.assertEqual(item['category'],key)
                    self.assertNotIn(item['id'],found)
                    found[item['id']] = item
                    n += 1
                link = page['next']
            self.assertEqual(n, info['count'])
        self.assertEqual(desc['size'],len(found))
        self.assertEqual(desc['full_language_entries'],12)
        self.assertEqual(desc['facets'],{k:sorted({d[k] for d in self.items}) for k in agent.FIELDS})
        self.assertEqual(found,self.examples)
        print('Matched',len(found),'references on',len(visited),'pages.')

    def test_quickstarts(self):
        for loc in agent.LANGUAGES:
            path = HOME/('README.md' if loc=='en' else 'docs/i18n/README.'+loc+'.md')
            lines = path.read_text(encoding='utf-8').splitlines()
            cmds = [shlex.split(l)[3:] for l in lines if l.startswith('python -B scripts/agent.py ')]
            self.assertEqual([c[0] for c in cmds[:3]],['describe','search','get'])
            info, results, record = [cli(*c) for c in cmds[:3]]
            self.assertEqual(info['size'],len(self.items))
            self.assertEqual(results['candidates'][0]['id'],EXAMPLE)
            self.assertEqual(results['candidates'][0]['purpose'],'heatmap')
            self.assertTrue(results['candidates'][0]['intent_match'])
            self.assertEqual(record['language'],loc)
            self.assertEqual(record['prompt'],self.examples[EXAMPLE]['content'][loc]['draw'])

    def test_ranking(self):
        # Keep the original top hits against fixed competing entries. New papers
        # can legitimately outrank old ones on a broad query in the live catalog.
        pool = [d for d in self.items if d['featured']]
        pool += [self.examples[k] for k in ('ee6d26d46481','f55d3cf7088c','560247e4a420')]
        ui = agent.load('data/interface.json')
        for query,expected in [('shared scale heatmap',EXAMPLE),('多智能体流程图回退验证','1b8702bf7a9c')]:
            for lang in agent.LANGUAGES:
                args = Namespace(query=query,lang=lang,offset=0,limit=3,**dict.fromkeys(agent.FIELDS))
                self.assertEqual(agent.search(pool,args,ui)['candidates'][0]['id'],expected)

    def test_retrieval(self):
        top=cli('search','多智能体流程图回退验证')['candidates'][0]
        self.assertTrue(top['intent_match'])
        self.assertTrue({'回退','验证'} & set(top['matches']))
        self.assertEqual(cli('search','STAR-PólyaMath 多智能体流程图回退验证')['candidates'][0]['id'],'1b8702bf7a9c')
        heat=cli('search','shared scale heatmap')['candidates'][0]
        self.assertEqual(heat['purpose'],'heatmap')
        self.assertIn('scale',heat['matches'])
        query = ('search','--purpose','heatmap','--venue','CVPR','--year','2024')
        r = cli(*query)
        self.assertTrue(r['candidates'])
        for c in r['candidates']:
            self.assertEqual((c['purpose'],c['venue'],str(c['year'])),('heatmap','CVPR','2024'))
        self.assertEqual(cli('search','--purpose','architecture','--offset','1','--limit','1')['candidates'],
                         cli('search','--purpose','architecture')['candidates'][1:2])
        for args in [('search','zzxqxqzz'), ('search','--year','1900')]:
            r = cli(*args)
            self.assertEqual((r['status'],r['candidates']),('no_match',[]))
        for args in [('search',),('search','--limit','11','plot'),('get','unknown','--mode','draw'),('get',EXAMPLE)]:
            cli(*args,error=True)

    def test_selection(self):
        d = next(x for x in self.items if len(x['content'])==1)
        for mode in ('draw','revise'):
            r = cli('get',d['id'],'--lang','ja','--mode',mode)
            self.assertTrue(r['fallback'])
            self.assertEqual(r['language'],'zh-CN')
            self.assertEqual(r['paper_defaults'],agent.load('agent.json')['paper_defaults'])
            self.assertIn('white',r['application_prompt'])
            self.assertIn('Times New Roman',r['application_prompt'])
            self.assertTrue(r['application_prompt'].endswith(r['prompt']))
            self.assertEqual(r['prompt'],d['content']['zh-CN'][mode])
            self.assertEqual(r['source']['paper'],d['paper'])
            self.assertEqual(r['sha256'],d['sha256'])
        with self.assertRaisesRegex(ValueError,'changed entry'):
            agent.select([dict(d,title='changed')],d['id'],'revise','en')
        lock = agent.load('scripts/review-lock.json')
        with tempfile.TemporaryDirectory(dir=HOME) as temp, patch.object(agent,'ROOT',Path(temp)), patch.object(agent,'load',return_value=lock):
            f = Path(temp)/d['image']
            f.parent.mkdir(parents=True)
            for fake in (None, b'wrong image'):
                if fake:
                    f.write_bytes(fake)
                with self.assertRaisesRegex(ValueError,'reference image'):
                    agent.select([d],d['id'],'draw','en')

    def test_detail_crop(self):
        from test_gate import full_fixture
        for key in agent.DETAIL_LOCKS:
            entry=self.examples[key]
            actual=cli('get',key,'--mode','revise')
            self.assertEqual(actual.get('detailCrop'),entry.get('detailCrop'))
            self.assertEqual(actual['prompt'],entry['content']['zh-CN']['revise'])
            data=(HOME/self.examples[EXAMPLE]['image']).read_bytes()
            main=full_fixture(entry,agent.digest(data))
            crop=main['detailCrop']
            reviewed={key:agent.record_digest(main)}
            with tempfile.TemporaryDirectory(dir=HOME) as temp, patch.object(agent,'ROOT',Path(temp)), patch.object(agent,'load',return_value=reviewed):
                f=Path(temp)/main['image']
                f.parent.mkdir(parents=True)
                f.write_bytes(data)
                detail=Path(temp)/crop['image']
                for bad in (None,data):
                    if bad:
                        detail.write_bytes(bad)
                    with self.assertRaisesRegex(ValueError,'reference image'):
                        agent.select([main],key,'draw','en')
                detail.write_bytes((HOME/crop['image']).read_bytes())
                for mode in ('draw','revise'):
                    result=agent.select([main],key,mode,'en')
                    self.assertEqual(result['detailCrop'],crop)
                    self.assertEqual(result['image'],main['image'])
                    self.assertEqual(result['prompt'],main['content']['zh-CN'][mode])

    def test_structure_scope(self):
        with tempfile.TemporaryDirectory(dir=HOME) as temp:
            svg = Path(temp)/'test.svg'
            cmd = ('check',EXAMPLE,'--mode','revise','--svg',str(svg),'--label','Input')
            start = '<svg viewBox="0 0 100 80">'
            base = '<rect width="100%" height="100%" fill="#fff"/>'
            body = '<rect width="80" height="40"/><text x="5" y="20">Input</text>'
            for bad in ('',base.replace('#fff','#121730'),base.replace('#fff','url(#bg)'),base.replace('100%','30%'),base+base.replace('#fff','black')):
                svg.write_text(start+bad+body+'</svg>',encoding='utf-8')
                cli(*cmd,error=True)
            self.assertEqual(cli(*cmd,'--author-canvas')['canvas'],'author_override_unchecked')
            start += base
            svg.write_text(start+body+'</svg>',encoding='utf-8')
            self.assertEqual(cli(*cmd)['scope'],'structure_only')
            cli(*cmd,'--label','Output',error=True)
            cli(*cmd,'--label','Input',error=True)
            for content in ('<image/>','<text>Input</text>',body+'<script/>',body+'<defs><image/></defs>'):
                svg.write_text(start+content+'</svg>',encoding='utf-8')
                cli(*cmd,error=True)


if __name__=='__main__':
    unittest.main(verbosity=2)


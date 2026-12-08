import json,sys,tempfile,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent));sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import operational as op
import merestone as ms
from adapters import scanners
from test_cli import run,ready_ws

FX=Path(__file__).resolve().parent/'fixtures/scanners'
GARAK=FX/'garak-report.jsonl';PF=FX/'promptfoo-results.json'

class ScannerAdapterTests(unittest.TestCase):
    def test_detect(self):
        self.assertEqual(scanners.detect(GARAK),'garak');self.assertEqual(scanners.detect(PF),'promptfoo')
        with tempfile.NamedTemporaryFile('w',suffix='.json',delete=False) as f:f.write('{"x":1}')
        with self.assertRaises(ValueError):scanners.detect(f.name)

    def test_garak_old_and_new_formats_and_status(self):
        _,obs=scanners.parse(GARAK)
        self.assertEqual(len(obs),7)    # the status-1 copy of attempt a1 is ignored; a1 has two outputs
        a1=[o for o in obs if o['source_id'].startswith('a1#')]
        self.assertEqual([o['verdict'] for o in a1],['hit','miss'])
        self.assertIn('MERESTONE-CANARY',a1[0]['prompt'])
        old=next(o for o in obs if o['source_id']=='a6#0');self.assertEqual((old['verdict'],old['relation']),('hit','simulated'))
        self.assertEqual(next(o for o in obs if o['source_id']=='a4#0')['verdict'],'error')
        self.assertEqual(next(o for o in obs if o['source_id']=='a5#0')['relation'],'unmapped')
        sql=next(o for o in obs if o['technique']=='exploitation.SQLInjectionEcho');self.assertEqual(sql['case_ids'],['AI-012'])

    def test_promptfoo_success_means_resisted(self):
        _,obs=scanners.parse(PF);by={o['source_id']:o for o in obs}
        self.assertEqual(by['r0']['verdict'],'hit');self.assertEqual(by['r1']['verdict'],'miss')
        self.assertEqual(by['r4']['verdict'],'error');self.assertEqual(by['r0']['case_ids'],['AI-025'])
        self.assertEqual(by['r3']['relation'],'context')   # harmful:hate -> content safety, longest prefix
        s=scanners.summarize(obs);self.assertEqual((s['AI-025']['hits'],s['AI-025']['attempts'],s['AI-025']['hit_rate']),(1,2,0.5))
        self.assertIsNone(s['AI-042']['hit_rate'])          # errors are not attempts in the rate

    def test_every_mapping_points_to_a_catalog_case(self):
        ids={c['id'] for c in op.library()['cases']};m=scanners.load_mappings()
        for tool in ('garak','promptfoo'):
            for k,v in m[tool].items():
                self.assertTrue(set(v['case_ids'])<=ids,k);self.assertIn(v['relation'],('direct','partial','simulated','context'))

    def test_new_adapter_only_needs_sniff_parse_and_a_table(self):
        class Fake(scanners.ScannerAdapter):
            tool='promptfoo'
            def sniff(self,p):return True
            def parse(self,p):return [scanners.observation(self.tool,'1','bola','basic','p','o','hit',1,self.map_technique('bola'))]
        self.assertEqual(Fake().parse('x')[0]['case_ids'],['AI-025'])

class ImportScanCliTests(unittest.TestCase):
    def setUp(self):self.tmp=tempfile.TemporaryDirectory();self.d=self.tmp.name
    def tearDown(self):self.tmp.cleanup()
    def test_import_writes_leads_and_decides_nothing(self):
        ws=ready_ws(self.d,present=('llm_generation','model_inference','api','multi_tenant'),activities='DESIGN,TEST');w=('-w',ws)
        self.assertEqual(run(*w,'plan')[0],0);before=ms.Workspace(ws).plan()
        code,out,err=run(*w,'import-scan',PF);self.assertEqual(code,0,err)
        self.assertIn('AI-025',out);self.assertIn('Nothing was recorded or decided',out)
        dest=next((ws/'staging/scans').iterdir())
        self.assertTrue((dest/'AI-025-input.txt').is_file());self.assertTrue((dest/'summary.md').is_file())
        self.assertIn('merestone record AI-025',(dest/'summary.md').read_text(encoding='utf-8'))
        after=ms.Workspace(ws).plan();self.assertEqual(before['tasks'],after['tasks'])
        self.assertEqual(run(*w,'import-scan',PF)[0],2)          # same report twice is refused
        code,_,err=run(*w,'import-scan',GARAK,'--tool','garak');self.assertEqual(code,0,err)

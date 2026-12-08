import sys,tempfile,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent));sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import operational as op
import merestone as ms
from test_cli import run,ready_ws,notes

PRESENT=('retrieval','llm_generation','model_inference','multi_tenant')

class QuickReviewTests(unittest.TestCase):
    def setUp(self):self.tmp=tempfile.TemporaryDirectory();self.d=self.tmp.name
    def tearDown(self):self.tmp.cleanup()

    def test_suggestion_prefers_applicable_high_priority_cases(self):
        a=op.profile('rag');r=a['routes'][0]
        for k in r['capabilities']:r['capabilities'][k]='present' if k in PRESENT else 'absent'
        picks=op.suggest_quick_cases(a)
        self.assertLessEqual(len(picks),5);self.assertEqual(picks[0]['case_id'],'AI-006')
        self.assertTrue(all(p['applicability']=='APPLICABLE' for p in picks))

    def test_validation_rejects_bad_depth(self):
        a=op.profile('rag')
        for bad in (['CORE-001'],['AI-999'],[]):
            a['depth']={'mode':'quick','case_ids':bad,'rationale':'r'}
            with self.assertRaises(ValueError):op.validate_architecture(a)
        a['depth']={'mode':'quick','case_ids':['AI-001','AI-002','AI-003','AI-006','AI-011','AI-012'],'rationale':'r'}
        with self.assertRaises(ValueError):op.validate_architecture(a)   # more than five

    def test_quick_scope_closes_while_global_code_stays_2(self):
        ws=ready_ws(self.d,present=PRESENT,activities='DESIGN,TEST',protocols=[('AI-006','original,benign')]);w=('-w',ws)
        code,out,_=run(*w,'quick');self.assertEqual(code,0);self.assertIn('AI-006',out)
        code,_,err=run(*w,'quick','--cases','AI-006','--rationale','tenant isolation is the main risk');self.assertEqual(code,0,err)
        code,_,err=run(*w,'quick','--cases','CORE-001','--rationale','x');self.assertEqual(code,2)
        self.assertEqual(run(*w,'plan')[0],0)
        plan=ms.Workspace(ws).plan()
        for t in plan['tasks']:
            if t['applicability']=='APPLICABLE' and t['case_id'].startswith(('CORE-','CFG-')):
                code,_,err=run(*w,'review',ms.alias(t),'--result','PASS','--note','review=checked','--reviewer','Rev','--observations','ok');self.assertEqual(code,0,err)
        common=('--expected','only tenant A docs','--identity','tenant-a','--adaptation','own query')
        for v in ('original','benign'):
            code,_,err=run(*w,'record','AI-006','--variant',v,'--result','PASS','--observed','only A',*common,*notes(v));self.assertEqual(code,0,err)
        self.assertEqual(run(*w,'decide','AI-006','--reviewer','R','--observations','o','--cleanup-confirmed')[0],0)
        plan,r=ms.Workspace(ws).check()
        self.assertEqual(r['quick']['quick_exit_code'],0)
        self.assertGreater(r['quick']['deferred_obligations'],0)
        self.assertEqual(r['exit_code'],2)          # deferred obligations are never hidden
        code,out,_=run(*w,'status');self.assertEqual(code,2);self.assertIn('Quick scope',out);self.assertIn('deferred',out)
        self.assertEqual(run(*w,'report','--format','both')[0],2);run(*w,'report','--format','html','--layout','document')
        files=list((ws/'reports').glob('report-*'));self.assertGreaterEqual(len(files),2)
        for f in files:self.assertIn('Quick review',f.read_text(encoding='utf-8'),f.name)

    def test_new_quick_preselects_cases_and_full_removes_them(self):
        ws=Path(self.d)/'q'
        self.assertEqual(run('new',ws,'--profile','rag','--quick')[0],0)
        a=op.read(ws/'architecture.json');self.assertEqual(a['depth']['mode'],'quick');self.assertTrue(1<=len(a['depth']['case_ids'])<=5)
        self.assertEqual(run('-w',ws,'quick','--full')[0],0);self.assertNotIn('depth',op.read(ws/'architecture.json'))

    def test_plans_without_depth_have_no_quick_result(self):
        for p in sorted((Path(op.ROOT)/'examples/pilots-final').glob('*/plan.json')):self.assertNotIn('quick',op.check_plan(op.read(p)))

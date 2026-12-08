import re,sys,tempfile,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent));sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import i18n
import operational as op
import report_html as rh
from test_cli import run,ready_ws

ROOT=Path(__file__).resolve().parents[1]
# Tokens that must survive translation unchanged: IDs, code spans, markers and placeholders.
TOKENS=re.compile(r'\b(?:AI|CORE|CFG|CTL|SCN|T-AI|EX-T-AI)-[0-9]{3}\b|`[^`]*`|MERESTONE_[A-Z_]+|\{[a-z_]+\}')

class SpanishCatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.lib=op.library();cls.es=i18n.table('es')

    def test_every_catalog_string_is_translated_and_none_is_orphaned(self):
        need=i18n.translatable_strings(self.lib)
        self.assertEqual(i18n.missing(self.lib,'es'),[],'add the Spanish translation to catalog/i18n/es.json')
        self.assertEqual(sorted(set(self.es)-need),[],'remove translations whose English source no longer exists')
        self.assertTrue(all(v.strip() for v in self.es.values()))

    def test_translations_keep_identifiers_and_markers(self):
        bad=[(t,k[:60]) for k,v in self.es.items() for t in TOKENS.findall(k) if t not in v]
        self.assertEqual(bad,[])

    def test_localize_changes_prose_only(self):
        les=i18n.localize(self.lib,'es')
        self.assertEqual(les['sha256'],self.lib['sha256'])
        for a,b in zip(self.lib['cases'],les['cases']):
            for k in ('id','module','activity','control_ids','technique_ids','applies_if','revision'):self.assertEqual(a[k],b[k])
        self.assertNotEqual(self.lib['cases'][0]['title'],les['cases'][0]['title'])
        self.assertIs(i18n.localize(self.lib,'en'),self.lib)
        with self.assertRaises(ValueError):i18n.localize(self.lib,'fr')

    def test_spanish_fieldcard_and_english_unchanged(self):
        c=next(x for x in self.lib['cases'] if x['id']=='AI-006')
        self.assertEqual(op.render_case(c,self.lib),(ROOT/'playbook/fieldcards/AI-006.md').read_text(encoding='utf-8'))
        es=op.render_case(c,self.lib,'es')
        for h in ('## Objetivo y riesgo','## Procedimiento','## Notas de campo','## Evidencia','## Recomendaciones','- FAIL: ','- PASS: '):self.assertIn(h,es)
        self.assertEqual(es,(ROOT/'playbook/es/fieldcards/AI-006.md').read_text(encoding='utf-8'))

    def test_ui_placeholders_match(self):
        for en,es in i18n.UI['es'].items():
            self.assertEqual(sorted(re.findall(r'\{\w+\}',en)),sorted(re.findall(r'\{\w+\}',es)),en)

class SpanishReportTests(unittest.TestCase):
    def setUp(self):self.tmp=tempfile.TemporaryDirectory();self.d=self.tmp.name
    def tearDown(self):self.tmp.cleanup()

    def test_reports_in_spanish_keep_results(self):
        plan=op.read(ROOT/'examples/pilots-final/rag-vulnerable/plan.json');r=op.check_plan(plan)
        en=op.report_markdown(plan,r);es=op.report_markdown(plan,r,(),'es')
        self.assertTrue(es.startswith('# Reporte Merestone'));self.assertIn('## Cobertura',es);self.assertIn('## Resultados por frontera',es)
        self.assertEqual(en,op.report_markdown(plan,r,(),'en'))
        # Identifiers and results are never translated.
        for t in plan['tasks']:self.assertIn(t['case_id'],es)
        self.assertEqual(es.count('| FAIL |'),en.count('| FAIL |'))
        for layout in ('board','document'):
            h=rh.render_html(plan,r,layout=layout,lang='es')
            self.assertIn('lang="es"',h);self.assertIn('Código de salida',h);self.assertNotIn('Exit code',h)
            self.assertIn('lang="en"',rh.render_html(plan,r,layout=layout))
        self.assertEqual(rh._LANG,'en')

    def test_cli_report_lang_es(self):
        ws=ready_ws(self.d);w=('-w',ws)
        self.assertEqual(run(*w,'plan')[0],0)
        code,out,err=run(*w,'report','--format','both','--lang','es')
        self.assertEqual(code,2,err)
        reports=sorted(Path(ws,'reports').glob('report-*'))
        md=next(p for p in reports if p.suffix=='.md').read_text(encoding='utf-8');html=next(p for p in reports if p.suffix=='.html').read_text(encoding='utf-8')
        self.assertIn('# Reporte Merestone',md);self.assertIn('tablero de evaluación',html)

if __name__=='__main__':unittest.main()

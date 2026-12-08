"""Spanish mode of the local web interface: coverage of the strings and the server's language per request."""
import json, re, sys, threading, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import merestone as ms
import ui_server
import ui_strings
from test_cli import ready_ws
import test_ui

ROOT = Path(__file__).resolve().parents[1]
TOKEN = re.compile(r'</?(?:b|code|span|a|br)\b[^>]*>|`[^`]+`|\b(?:merestone|DESIGN|CONFIG|TEST|REDTEAM|PASS|FAIL|CASE@ID|ROUTE-2|ORDERS|SHA-256|check-plan|merestone\.json|templates/finding-v3\.json)\b')


class StringTableTests(unittest.TestCase):
    def test_every_interface_and_server_string_has_a_spanish_translation(self):
        r = ui_strings.check('es')
        self.assertGreater(r['client'], 500); self.assertGreater(r['server'], 100)
        self.assertEqual(r['missing'], []); self.assertEqual(r['orphans'], []); self.assertEqual(r['placeholders'], [])

    def test_translations_keep_markup_commands_and_fixed_terms(self):
        for en, es in ui_strings.table('es').items():
            if en == es: continue
            self.assertEqual(sorted(TOKEN.findall(en)), sorted(TOKEN.findall(es)), en)

    def test_extractor_reads_templates_plain_strings_and_nested_expressions(self):
        src = '<script nonce="__NONCE__">L`A ${x?L`b ${y}`:\'c\'} d`; tr(\'Plain\'); N("Kept"); xL`no`;</script>'
        self.assertEqual(ui_strings.client_keys(src), ['A {0} d', 'b {0}', 'Plain', 'Kept'])


class SpanishServerTests(test_ui.UiServerTests):
    """The same server in Spanish: chosen per request with X-Merestone-Lang."""

    def es(self, path, body=None):
        return self.api(path, body, headers={'X-Merestone-Lang': 'es'})

    def test_static_state_and_fieldcards_follow_the_request_language(self):
        ws = ready_ws(self.d, present=('retrieval', 'llm_generation', 'multi_tenant'), activities='DESIGN,TEST'); self.start(ws)
        _, en = self.api('static'); _, es = self.es('static')
        self.assertEqual((en['lang'], es['lang']), ('en', 'es'))
        self.assertEqual(es['items']['authorization']['label'], 'Permiso para probar')
        self.assertEqual(es['activities']['TEST'], 'Pruebas técnicas con un protocolo congelado, variantes y evidencia.')
        self.assertEqual(es['state_meta']['FAIL'][0], 'Fallido'); self.assertEqual(es['code_meta']['2'][0], 'Incompleto o sin verificar')
        self.assertIn('Datos y memoria', es['cap_groups'])
        self.assertTrue(es['guide'][0]['q'].startswith('¿'))
        self.assertNotEqual(en['cases']['AI-006']['title'], es['cases']['AI-006']['title'])
        self.assertEqual(en['cases'].keys(), es['cases'].keys())                  # IDs and rules never change
        self.assertEqual(en['cases']['AI-006']['applies_if'], es['cases']['AI-006']['applies_if'])
        _, fen = self.api('fieldcard?case=AI-006'); _, fes = self.es('fieldcard?case=AI-006')
        self.assertIn('Procedimiento', fes['html']); self.assertNotIn('Procedimiento', fen['html'])
        self.assertEqual(self.api('plan', {})[0], 200)
        _, st_en = self.api('state'); _, st_es = self.es('state')
        t_en = {t['task_id']: t for t in st_en['plan']['tasks']}; t_es = {t['task_id']: t for t in st_es['plan']['tasks']}
        self.assertEqual(t_en.keys(), t_es.keys())
        tid = next(k for k, t in t_en.items() if t['case_id'] == 'AI-006')
        self.assertNotEqual(t_en[tid]['title'], t_es[tid]['title'])
        self.assertEqual({k: t['bucket'] for k, t in t_en.items()}, {k: t['bucket'] for k, t in t_es.items()})

    def test_errors_are_translated_and_cli_messages_stay_english(self):
        ws = ready_ws(self.d); self.start(ws)
        code, err = self.es('open', {'folder': 'nowhere'})
        self.assertEqual(code, 400); self.assertEqual(err['error'], '"nowhere" no es un espacio de trabajo de Merestone.')
        self.assertEqual(err['hint'], 'Elige una carpeta que contenga merestone.json.')
        self.assertEqual(self.es('fieldcard?case=NOPE')[1]['error'], 'Caso desconocido: NOPE.')
        self.assertEqual(self.api('fieldcard?case=NOPE')[1]['error'], 'Unknown case NOPE.')
        code, err = self.es('route', {'op': 'edit', 'route': 'ROUTE-1', 'access': 'sideways'})
        self.assertEqual(code, 400); self.assertNotIn('ruta', err['error'].lower())  # from the CLI: English, as documented

    def test_report_from_the_interface_is_written_in_its_language(self):
        ws = ready_ws(self.d); self.start(ws)
        self.assertEqual(self.api('plan', {})[0], 200)
        code, res = self.es('report', {'format': 'md', 'layout': 'board'})
        self.assertEqual(code, 200)
        text = (ws / 'reports' / res['files'][0]).read_text(encoding='utf-8')
        self.assertIn('Cobertura', text)

    def test_page_embeds_the_table_and_the_starting_language(self):
        ws = ready_ws(self.d)
        self.srv, self.app = ui_server.make_server(ms, ws, 0, self.d, lang='es'); ms.S.on = False
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()
        self.base = f'http://127.0.0.1:{self.app.port}'; self.cookie = f'merestone_{self.app.port}={self.app.token}'
        code, _, raw = self.req('/', xhdr=False); page = raw.decode()
        self.assertEqual(code, 200); self.assertNotIn('__UI_I18N__', page)
        data = json.loads(re.search(r'<script type="application/json" id="i18n">(.*?)</script>', page, re.S).group(1))
        self.assertEqual(data['default'], 'es'); self.assertEqual(data['es']['Save route'], 'Guardar ruta')
        self.assertNotIn('</', re.search(r'id="i18n">(.*?)</script>', page, re.S).group(1))
        code, _, raw = self.req('/', cookie=False, xhdr=False)                      # pages before the session use the starting language
        self.assertEqual(code, 403); self.assertIn('Abre el enlace desde tu terminal'.encode(), raw)
        self.assertEqual(self.api('static')[1]['lang'], 'es')                     # no header: the starting language


# Only the Spanish tests above run from this class, not the inherited English ones (test_ui runs those).
for _name in [n for n in vars(test_ui.UiServerTests) if n.startswith('test_')]:
    setattr(SpanishServerTests, _name, None)

if __name__ == '__main__':
    unittest.main()

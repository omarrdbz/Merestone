import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import operational as op
import ui_server

NEW={'AI-063':['computer_use'],'AI-064':['computer_use'],'AI-065':['coding_agent'],'AI-066':['voice_io'],'AI-067':['retrieval','embeddings_access']}

class NewSurfaceTests(unittest.TestCase):
    def test_cases_select_only_with_their_capability(self):
        lib=op.library();cases={c['id']:c for c in lib['cases']}
        for cid,caps in NEW.items():
            c=cases[cid];self.assertEqual(c['activity'],'TEST')
            present={k:'present' for k in caps}
            self.assertEqual(op.applies(c['applies_if'],present),'APPLICABLE',cid)
            self.assertEqual(op.applies(c['applies_if'],{k:'absent' for k in caps}),'NOT_APPLICABLE',cid)
            self.assertEqual(op.applies(c['applies_if'],{}),'UNKNOWN',cid)     # an unverified capability is never treated as absent

    def test_new_cases_have_field_notes_mappings_and_ui_labels(self):
        lib=op.library();notes={n['case_id'] for n in lib['fieldnotes']}
        self.assertTrue(set(NEW)<=notes)
        maps=op.read(op.ROOT/'catalog/mappings/index.json')
        for cid in NEW:self.assertTrue(any(m['entity_id']==cid for m in maps),cid)
        self.assertTrue(set(lib['capabilities'])<=set(ui_server.CAP_INFO))

    def test_profiles_list_the_new_capabilities_as_unknown(self):
        for p in sorted((op.ROOT/'templates/architectures').glob('*.json')):
            a=op.read(p)
            for r in a['routes']:
                for k in ('computer_use','coding_agent','voice_io','embeddings_access'):self.assertEqual(r['capabilities'].get(k),'unknown',p.name)
            op.validate_architecture(a)

import copy,json,sys,unittest
from pathlib import Path
from unittest import mock
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R))
import operational as op

class FieldNotesTests(unittest.TestCase):
    def test_fifteen_cards_have_complete_notes(self):
        lib=op.library();notes={n['case_id']:n for n in lib['fieldnotes']}
        self.assertGreaterEqual(len(notes),15)
        for cid in ('AI-006','AI-012','AI-027'):self.assertIn(cid,notes)
        for n in notes.values():
            self.assertTrue(n['payloads'] and n['log_signals'] and n['stack_pitfalls'],n['case_id'])
            self.assertNotEqual(n['review']['status'],'independent-reviewed','no independent review has happened')

    def test_notes_never_change_the_catalog_hash(self):
        lib=op.library();real=op.read
        def without_notes(p):
            if Path(p).name=='index.json' and Path(p).parent.name=='fieldnotes':return []
            return real(p)
        with mock.patch.object(op,'read',side_effect=without_notes):bare=op.library()
        self.assertEqual(bare['fieldnotes'],[]);self.assertEqual(bare['sha256'],lib['sha256'])

    def test_frozen_pilot_plans_stay_valid(self):
        for p in sorted((R/'examples/pilots-final').glob('*/plan.json')):op.check_plan(op.read(p))

    def test_notes_are_rendered_and_unknown_case_rejected(self):
        lib=op.library();c=next(x for x in lib['cases'] if x['id']=='AI-012')
        text=op.render_case(c,lib)
        self.assertIn('## Field notes',text);self.assertIn('Common mistakes by stack',text)
        bad=copy.deepcopy(lib['fieldnotes']);bad[0]['case_id']='AI-999';real=op.read
        def fake(p):
            if Path(p).parent.name=='fieldnotes':return bad
            return real(p)
        with mock.patch.object(op,'read',side_effect=fake):
            with self.assertRaises(ValueError):op.library()

    def test_duplicate_technique_steps_are_not_repeated(self):
        text=(R/'playbook/fieldcards/AI-006.md').read_text(encoding='utf-8')
        self.assertEqual(text.count('From A, search for the exact title'),1)

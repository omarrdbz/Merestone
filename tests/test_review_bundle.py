import json,subprocess,sys,tempfile,unittest,zipfile
from pathlib import Path
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'scripts'))
import build_review_bundle as b

@unittest.skipUnless((R/'.git').exists(),'needs a git checkout')
class ReviewBundleTests(unittest.TestCase):
    def test_bundle_contains_head_and_hashes(self):
        with tempfile.TemporaryDirectory() as d:
            out=Path(d)/'bundle.zip';meta=b.build(out,skip_checks=True)
            with zipfile.ZipFile(out) as z:
                names=set(z.namelist());bundle=json.loads(z.read('BUNDLE.json'))
            self.assertTrue('merestone/README.md' in names,'README missing from bundle')
            self.assertTrue('merestone/fieldguide.py' in names,'engine missing from bundle')
            self.assertEqual(bundle['commit'],subprocess.run(['git','rev-parse','HEAD'],cwd=R,capture_output=True,text=True).stdout.strip())
            self.assertEqual(set(bundle['files']),names-{'BUNDLE.json'})
            self.assertEqual(meta['check_exit_codes'],{})

    def test_refuses_to_overwrite(self):
        with tempfile.TemporaryDirectory() as d:
            out=Path(d)/'bundle.zip';out.write_bytes(b'x')
            with self.assertRaises(SystemExit):b.build(out,skip_checks=True)

class ReviewPackageDocsTests(unittest.TestCase):
    def test_claims_register_has_unique_ids_and_form_is_pending(self):
        import re
        text=(R/'docs/review-package/claims-register.md').read_text(encoding='utf-8')
        ids=re.findall(r'^\| (C-\d\d) \|',text,flags=re.M)
        self.assertGreaterEqual(len(ids),15);self.assertEqual(len(ids),len(set(ids)))
        form=(R/'docs/review-package/review-findings-form.md').read_text(encoding='utf-8')
        self.assertIn('PENDING',form)

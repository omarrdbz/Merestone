import subprocess,sys,unittest
from pathlib import Path
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'scripts'))
import update_manifest as um

@unittest.skipUnless((R/'.git').exists(),'needs a git checkout')
class ManifestTests(unittest.TestCase):
    def test_manifest_matches_tracked_files(self):
        changed,_=um.drift()
        self.assertEqual(changed,[],'Run: python scripts/update_manifest.py')

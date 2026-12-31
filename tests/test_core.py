import tempfile, unittest, pathlib
from file_organizer import core
class T(unittest.TestCase):
    def setUp(self):
        self.d=pathlib.Path(tempfile.mkdtemp())
        (self.d/"a.jpg").write_bytes(b"img"); (self.d/"b.pdf").write_bytes(b"doc"); (self.d/"c.xyz").write_bytes(b"?")
    def test_plan_apply(self):
        plan=core.plan_organize(self.d); self.assertEqual(len(plan),3)
        core.apply_plan(plan)
        self.assertTrue((self.d/"Images/a.jpg").exists()); self.assertTrue((self.d/"Documents/b.pdf").exists())
    def test_dupes(self):
        (self.d/"copy.jpg").write_bytes(b"img")
        self.assertEqual(len(core.find_dupes(self.d)),1)
    def test_sync(self):
        dst=self.d/"backup"; plan=core.plan_sync(self.d,dst)
        core.apply_sync([p for p in plan if "backup" not in str(p[0])])
        self.assertTrue((dst/"a.jpg").exists())
if __name__=="__main__": unittest.main()

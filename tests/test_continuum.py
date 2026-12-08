import contextlib
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest

spec=importlib.util.spec_from_file_location('continuum',Path(__file__).resolve().parents[1]/'continuum/scripts/continuum.py')
u=importlib.util.module_from_spec(spec); spec.loader.exec_module(u)

class ToolsTest(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.base=Path(self.tmp.name); self.root=self.base/'project'; self.root.mkdir()
        (self.root/'app.py').write_text('x = 1')
        self.out=io.StringIO(); self.redirect=contextlib.redirect_stdout(self.out); self.redirect.__enter__()
    def tearDown(self):
        self.redirect.__exit__(None,None,None); self.tmp.cleanup()
    def test_init_idempotent(self):
        u.init(self.root); p=self.root/'.continuum/STATE.md'; p.write_text('user state'); u.init(self.root); self.assertEqual(p.read_text(),'user state')
    def test_snapshot_and_drift(self):
        old=u.snapshot(self.root); (self.root/'app.py').write_text('x = 2'); (self.root/'new.py').write_text('y=1'); d=u.changes(old,u.snapshot(self.root)); self.assertEqual(d['modified'],['app.py']); self.assertEqual(d['added'],['new.py'])
    def test_exclusions(self):
        (self.root/'.env').write_text('secret'); u.init(self.root); s=u.snapshot(self.root); self.assertNotIn('.env',s['files']); self.assertNotIn('.continuum/START.md',s['files']); self.assertIn('.env',s['excluded'])
    def test_scope(self):
        b=self.base/'baseline.json'; u.dump(b,u.snapshot(self.root)); policy=self.base/'scope.json'; u.dump(policy,{'allow':['app.py'],'deny':[]}); (self.root/'app.py').write_text('x=2'); self.assertEqual(u.audit(self.root,b,policy),0); (self.root/'other.py').write_text('x=3'); self.assertEqual(u.audit(self.root,b,policy),1)
    def test_deny_wins(self):
        b=self.base/'baseline.json'; u.dump(b,u.snapshot(self.root)); policy=self.base/'scope.json'; u.dump(policy,{'allow':['app.py'],'deny':['app.py']}); (self.root/'app.py').write_text('x=2'); self.assertEqual(u.audit(self.root,b,policy),1)
    def test_pack_and_budget(self):
        u.init(self.root); out=self.base/'handoff.md'; u.pack(self.root,[],10000,out); self.assertIn('Mandatory rules',out.read_text()); with_error=self.base/'small.md';
        with self.assertRaises(ValueError): u.pack(self.root,[],1,with_error)
        self.assertFalse(with_error.exists())
    def test_traversal(self):
        u.init(self.root)
        with self.assertRaises(ValueError): u.pack(self.root,['../app.py'],10000,self.base/'bad.md')
    def test_no_overwrite(self):
        p=self.base/'baseline.json'; u.dump(p,{});
        with self.assertRaises(ValueError): u.dump(p,{})
    def test_deleted_file(self):
        old=u.snapshot(self.root); (self.root/'app.py').unlink(); self.assertEqual(u.changes(old,u.snapshot(self.root))['removed'],['app.py'])
    def test_rule_validation(self):
        with self.assertRaises(ValueError): u.validate_rules(['../**'])
        self.assertTrue(u.match('src/main.py','src/**')); self.assertFalse(u.match('src2/main.py','src/**'))

if __name__=='__main__': unittest.main()

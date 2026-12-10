import json, subprocess, sys, tempfile, unittest
from pathlib import Path
from main import analyze
ROOT=Path(__file__).resolve().parents[1]
FIXTURE=json.loads((ROOT/'examples/input.json').read_text())
class Tests(unittest.TestCase):
    def test_result_1(self):
        self.assertEqual(analyze(FIXTURE)['redirects'],1)
    def test_result_2(self):
        self.assertEqual(analyze(FIXTURE)['findings'],[])
    def test_invalid_1(self):
        with self.assertRaises(ValueError): analyze({'max_hops': 1, 'chain': []})
    def test_invalid_2(self):
        with self.assertRaises(ValueError): analyze({'max_hops': 1, 'chain': [{'url': 'http://example.invalid', 'status': 200, 'next': None}]})
    def test_invalid_3(self):
        with self.assertRaises(ValueError): analyze({'max_hops': 1, 'chain': [{'url': 'https://u:p@example.invalid', 'status': 200, 'next': None}]})
    def test_bad_schema(self):
        with self.assertRaises(ValueError): analyze({})
    def test_cli(self):
        r=subprocess.run([sys.executable,'-B',str(ROOT/'main.py'),str(ROOT/'examples/input.json')],capture_output=True,text=True)
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertEqual(json.loads(r.stdout),analyze(FIXTURE))
    def test_cli_invalid_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'bad.json';p.write_text('{')
            r=subprocess.run([sys.executable,'-B',str(ROOT/'main.py'),str(p)],capture_output=True,text=True)
            self.assertEqual(r.returncode,2)
            self.assertFalse(r.stdout)
    def test_edge_1(self):
        self.assertEqual(analyze({'max_hops': 0, 'chain': [{'url': 'https://example.invalid/a', 'status': 302, 'next': 'https://example.invalid/a'}, {'url': 'https://example.invalid/a', 'status': 200, 'next': None}]})['findings'],[{'index': 1, 'reason': 'repeated_url'}])
    def test_edge_2(self):
        self.assertEqual(analyze({'max_hops': 0, 'chain': [{'url': 'https://example.invalid/a', 'status': 302, 'next': 'https://example.invalid/b'}]})['over_limit'],True)

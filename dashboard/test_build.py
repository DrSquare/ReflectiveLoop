import json
import unittest
import tempfile
from unittest.mock import patch
from pathlib import Path
import build

class DashboardTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        build.main()
        raw=(build.DIST/'papers.js').read_text()
        cls.payload=json.loads(raw.split(' = ',1)[1].rstrip(';\n'))
        cls.manifest=json.loads((build.ROOT/'papers/manifest.json').read_text())['papers']

    def test_one_per_admitted_manifest_record(self):
        self.assertEqual({p['id'] for p in self.payload['papers']},{p['stem'] for p in self.manifest})
        self.assertEqual(len(self.payload['papers']),len(self.manifest))
        for paper in self.payload['papers']:
            self.assertTrue(paper['summary'])
            self.assertTrue(all(paper['detail'][x] for x in ('Contributions','Method','Results','Limitations')))
            self.assertTrue(paper['pdf'].startswith('https://arxiv.org/pdf/'))
            self.assertIn(paper['topic'],{t['id'] for t in self.payload['topics']})

    def test_published_output_allowlist(self):
        expected={'index.html','style.css','app.js','papers.js','_headers'}
        self.assertEqual({p.name for p in build.DIST.iterdir()},expected)

    def test_repeat_build_refuses_extra_output(self):
        with tempfile.TemporaryDirectory() as folder:
            dist = Path(folder) / 'dist'
            dist.mkdir()
            sentinel = dist / 'unexpected.txt'
            sentinel.write_text('benign regression sentinel')
            with patch.object(build, 'DIST', dist):
                with self.assertRaisesRegex(ValueError, 'refusing to publish'):
                    build.main()
            self.assertEqual(list(dist.iterdir()), [sentinel])
            self.assertEqual(sentinel.read_text(), 'benign regression sentinel')

    def test_new_paper_is_not_silently_labeled(self):
        row=build.source_item(self.manifest[0],{}, {'unclassified'})
        self.assertEqual(row['topic'],'unclassified')
        self.assertEqual(row['mode'],'unknown')
        self.assertEqual(row['tags'],[])

    def test_traversal_rejected(self):
        record=dict(self.manifest[0],stem='../private')
        with self.assertRaises(ValueError):
            build.source_item(record,{}, {'unclassified'})

if __name__=='__main__':
    unittest.main()

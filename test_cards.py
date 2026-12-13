import json
import unittest
from pathlib import Path
from make_cards import render_cards

class CardTests(unittest.TestCase):
    def test_original_catalog_is_usable(self):
        rows=json.loads(Path(__file__).with_name('prompts.json').read_text(encoding='utf-8'))
        self.assertEqual(len(rows),12)
        self.assertEqual(len({p['id'] for p in rows}),12)
        self.assertEqual({p['category'] for p in rows},{'memory','thanks','future','playful'})
        self.assertTrue(all(0<len(p['prompt'])<200 for p in rows))
        self.assertEqual(render_cards(rows).count('<article>'),12)

    def test_text_is_not_interpreted_as_html(self):
        output=render_cards([{'category':'<script>','prompt':'A & B <img src=x onerror=alert(1)>'}])
        self.assertNotIn('<script>',output)
        self.assertNotIn('<img',output)
        self.assertIn('A &amp; B &lt;img',output)

if __name__=='__main__':
    unittest.main()

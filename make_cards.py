"""Generate printable prompt cards locally; Python standard library only."""
import argparse
import html
import json
import random
from pathlib import Path

def render_cards(prompts):
    cards = ''.join('<article><small>'+html.escape(p['category'])+'</small><p>'+html.escape(p['prompt'])+'</p></article>' for p in prompts)
    return '<!doctype html><html lang="en"><meta charset="utf-8"><title>Christmas note prompt cards</title><style>body{font:18px Georgia;max-width:900px;margin:30px auto;padding:15px}main{display:grid;grid-template-columns:1fr 1fr;gap:16px}article{border:1px dashed #666;padding:24px;break-inside:avoid}small{font:12px sans-serif;text-transform:uppercase}p{line-height:1.5}@media print{body{margin:0}article{min-height:100px}}</style><h1>Christmas note prompt cards</h1><p>Choose one prompt. A sentence or two is enough. Participation is optional.</p><main>'+cards+'</main></html>'

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--count',type=int,default=12)
    parser.add_argument('--seed',type=int,default=2026)
    parser.add_argument('--output',type=Path,default=Path('cards.html'))
    args=parser.parse_args()
    prompts=json.loads(Path(__file__).with_name('prompts.json').read_text(encoding='utf-8'))
    if not 1 <= args.count <= len(prompts):
        parser.error('--count must be between 1 and '+str(len(prompts)))
    selected=random.Random(args.seed).sample(prompts,args.count)
    args.output.write_text(render_cards(selected),encoding='utf-8')
    print('Wrote',len(selected),'cards to',args.output)

if __name__=='__main__':
    main()

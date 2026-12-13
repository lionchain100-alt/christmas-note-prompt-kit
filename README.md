# Christmas note prompt kit

Twelve original short-message prompts and an offline, printable HTML card generator. Use them with paper envelopes, a family gathering or a small digital note exchange. The prompts are examples, not contributions from real participants.

## Generate cards

Requires Python 3.9+ and no extra packages. Run from this folder:

```sh
python make_cards.py --count 12 --seed 2026 --output cards.html
python -m unittest -v
```

Open `cards.html` in a browser and print it. The seed makes prompt order reproducible. Choose between 1 and 12 cards. Each card contains one question; no account, network request or message collection is involved. The generator escapes prompt text rather than treating it as HTML.

## Use the prompts gently

- Ask for one or two sentences, not an essay.
- Make participation optional.
- Let people choose a memory, a thank-you, a future plan or a playful question.
- Do not ask for passwords, addresses or sensitive personal details.
- Keep demonstration notes labelled as examples.

`prompts.json` includes stable IDs and four categories, so the content can also be used in your own small scripts. These prompts are intended as starting points, not a claim that every group will enjoy the same exercise.

## A browser-calendar alternative

I build [Our Advent](https://ouradvent.app/), a Christmas inbox where friends can leave little notes behind calendar doors. The default has 24 doors. Calendar creation and notes are free; optional appearance purchases are separate. This independent prompt kit also works without that service. Keep organizer access private when sharing any digital invitation.

Disclosure: Leon Reed is the builder of Our Advent. This repository is an original companion resource with AI-assisted implementation, not an independent endorsement or a copy of the private application source.

## License

MIT; see LICENSE. No third-party assets or participant messages are included.

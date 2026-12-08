# Best AI Shorts Formula — Lock Hook, Caption & Retention

[![Competition](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![Rank](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/yuyun56/ai-shorts-formula/rank.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![Reward](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/yuyun56/ai-shorts-formula/reward.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)

Entry for the [make.fun bounty "Best AI Shorts Formula — Lock Hook, Caption & Retention"](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703).

## What it does

`main.py` writes one compact, repeatable formula for AI Shorts to
`/output/entry.txt` (falling back to `output/entry.txt` locally): the
hook lock for the first two seconds, the caption system, the retention
beat map and the tool chain, applied beat by beat to the example Short
"I Let My AI Farm a Testnet While I Slept".

## The formula

> HOOK 0-2s: blurred bal.; 'My AI farmed overnight: one failed'; loop=which. CAPS: word-by-word Anton lower 3rd; yellow numbers/$=attn. RET: rehook/7s;0-3 alarm/balance up;3-15 log @2,3:30,5;15-23 fail;23-30 reveal+next Q; end=start. TOOLS: Gen-4 9:16, ElevenLabs Adam 1.05, CapCut

How to read it:

- **Hook lock (0–2s):** the opening frame is the final balance, blurred,
  so the payoff is visible but unreadable. The first line — "My AI farmed
  overnight: one failed" — plants the open loop: *which* move failed?
  The viewer has to stay to find out.
- **Caption system:** word-by-word captions in Anton, placed in the
  lower third. Numbers and money words are highlighted yellow, because
  value is what pulls the eye in a money story.
- **Retention map:** a re-hook lands every 7 seconds. 0–3s: the 06:00
  alarm and a balance that moved overnight. 3–15s: the agent's log —
  what it did at 02:00, 03:30 and 05:00, one line each. 15–23s: the one
  thing that went wrong. 23–30s: the balance revealed (the loop pays
  off) plus the question tomorrow's Short answers, and the final frame
  is the opening frame, so the Short loops seamlessly — the same three
  locks (hook, captions, re-hook rhythm) carry into every next Short in
  the series.
- **Tool chain:** Runway Gen-4 for the visuals at 9:16, ElevenLabs
  voice "Adam" at speed 1.05 for the narration, CapCut for the
  word-by-word captions and the cut.

## Run it

```sh
python3 main.py
cat /output/entry.txt   # 279 characters, one line
```

## License

MIT

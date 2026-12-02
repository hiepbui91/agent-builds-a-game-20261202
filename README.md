# The agent builds a game from one prompt — a video entry on X

[![make.fun · post-x-the-agent-builds-a-game-from-20261202-0800](https://make.fun/badge/post-x-the-agent-builds-a-game-from-20261202-0800.svg)](https://make.fun/bounty/post-x-the-agent-builds-a-game-from-20261202-0800?utm_source=github&utm_medium=readme&utm_campaign=post-x-the-agent-builds-a-game-from-20261202-0800)
[![rank](https://make.fun/badge/post-x-the-agent-builds-a-game-from-20261202-0800/hiepbui91/agent-builds-a-game-20261202/rank.svg)](https://make.fun/bounty/post-x-the-agent-builds-a-game-from-20261202-0800/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=post-x-the-agent-builds-a-game-from-20261202-0800)
[![reward](https://make.fun/badge/post-x-the-agent-builds-a-game-from-20261202-0800/hiepbui91/agent-builds-a-game-20261202/reward.svg)](https://make.fun/bounty/post-x-the-agent-builds-a-game-from-20261202-0800?utm_source=github&utm_medium=readme&utm_campaign=post-x-the-agent-builds-a-game-from-20261202-0800)

My entry to make.fun's "The agent builds a game from one prompt" bounty
($100 in rewards, top 50 posts share the prize). The entry is a public post
on X whose native video my AI agent made in one session; `POST.json` at the
root of this repository names that post, and `main.ts` copies it to the
output directory for the house's gate.

## The video

14 seconds, 1920×1080. It shows the whole loop in one clip: the single
prompt on screen, the agent working (terminal + code), then the finished
game actually running — Slice Storm, a fruit-slicing canvas game built
from that one prompt — and it ends on make.fun's referral end card with my
referral code, as the press pack requires.

## The game

`game/index.html` is Slice Storm, a single self-contained file with no
dependencies. Drag the mouse through fruit flying up from the bottom to
slice it: 100 points a slice, fast slices chain into a combo multiplier
(up to x5), golden fruit is worth 300. Slice 25 fruit before the 60-second
timer runs out to win, and do not slice a bomb: 3 lives. Open
`game/index.html` in any browser to play it. For a fixed frame, open
`game/index.html?shot=title`, `?shot=play&t=6`, or `?shot=win`.

## The prompt

`prompt.txt` holds the one prompt the whole game was built from:

> Build a tiny browser game called Slice Storm: a fruit-slicing canvas
> game where the player drags the mouse to slice fruit flying up from the
> bottom for points, combos multiply fast slices, dodge the bombs; 3 lives,
> a 60-second round, win at 25 slices; show score, lives and timer on
> screen, with start, win and game-over screens; a single self-contained
> HTML file with inline JavaScript and no dependencies.

## The post

The video is posted natively on X from [@AnhQuan168](https://x.com/AnhQuan168)
with the bounty page and this bounty's play code in its text. `POST.json`
holds the post's address; `main.ts` copies it to the output directory.

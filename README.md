# Otterly Daily Lite 🦦

**English** | [中文](README.zh-CN.md) | [日本語](README.ja.md) | [한국어](README.ko.md)

**Your AI has a schedule too.**

Most planners schedule *you*. Otterly Daily plans two lanes side by side:
what you do, and what your AI does while you're away — with rest protected,
handoffs written down, and whatever cannot fit flagged in the open instead
of silently squeezed.

**[▶ Try the 60-second demo](https://magnolooo.github.io/otterly-daily-lite/)** — no install, no account, runs
entirely in your browser.
**Install the skill** for Claude Code, Codex, and other agent clients:

```sh
npx skills add magnolooo/otterly-daily-lite
```

![Otterly Daily Lite demo: drag the home time later — rest stays protected, and what cannot fit is flagged in red](docs/demo.gif)

The demo speaks **English / 中文 / 日本語 / 한국어** (English by default) —
switch the language on the [demo page](https://magnolooo.github.io/otterly-daily-lite/)
and the whole interface, descriptions and preview screenshot follow.
Screenshots: [English](docs/screenshot-en.png) · [中文](docs/screenshot-zh.png) ·
[日本語](docs/screenshot-ja.png) · [한국어](docs/screenshot-ko.png)

The demo uses the **same interface as the full version** — the paid value
is functionality (multi-day plans, persistence, project reviews, the Mac
desktop-pet float, and the iPhone widget), not the UI.

## The idea in one afternoon

> It's 13:00, I finish at 18:00. I'm out 13:30–15:30 and need 30 minutes
> of rest when I get home. First I'll spend 15 minutes picking three
> portfolio pieces. The AI can start at 13:30; once it has my picks it
> drafts captions (45 min), then organises workshop signup questions
> (25 min). I need 20 minutes to pick final captions, done by 17:00.
> Plan my time and the AI's, and list what each handoff must show.

| Time | Who | Task & handoff condition |
|---|---|---|
| 13:00–13:15 | You | Pick three pieces; hand over three IDs and one requirement |
| 13:30–15:30 | Fixed | Out — no review work |
| 13:30–14:15 | AI | Long/short captions per piece; flag unverified items |
| 14:15–14:40 | AI | Workshop questions grouped; one-page FAQ draft |
| 15:30–16:00 | Rest | Home, rest — keep empty |
| 16:00–16:20 | You | Review the actual drafts; pick a version or note edits |

Your added work: **35 min**. AI planned work: **70 min** (a plan, not a
promise — a handoff counts when you can see the actual result).

Home 30 minutes late? Rest and review shift together, 10 minutes to spare.
Home at 16:30? The review no longer fits before 17:00 — Otterly Daily says
so, offers "move the deadline to 17:20", and waits. It never shortens your
rest, moves work into your outing, or quietly extends a deadline.
Try dragging the home time in the [demo](https://magnolooo.github.io/otterly-daily-lite/).

## What's in this repo

- **`index.html`** + **`assets/`** — the zero-install demo on the original
  Otterly Daily interface. No dependencies, no tracking. English / 中文 / 日本語 / 한국어, English by default.
- **`skills/otterly-daily/SKILL.md`** — the agent skill: dual-lane rules,
  rest protection, dependency and handoff handling, late-return replanning
  (only unstarted work moves), overflow honesty, replies in your language.
- **`skills/otterly-daily/scripts/validate_plan.py`** — a zero-dependency
  Python 3.9+ checker for plan JSON: same-lane overlaps (fixed/rest count
  on your lane; AI work may run in parallel), dependency order, deadlines,
  positive durations. Exit code 0/1/2, `--json` for machines.
- **`examples/`** — the three reference scenarios plus a blocked-dependency
  variant, with expected results.
- **`tests/`** — `python3 tests/test_validator.py` (or pytest).

No agent client? Open the demo and use **"Copy a prompt for your AI"** —
paste it into any chat.

## Free vs full

Lite finishes one real job: today, on two lanes, in the same UI as the
full version. The full version sells functionality and persistence,
not the interface and not un-crippling.

| | Lite (this repo) | Otterly Daily full |
|---|---|---|
| One-day dual-lane plan, rest protection, late-return replan, overflow flags | ✅ demo + skill | ✅ local scheduler |
| Handoff checklist | ✅ text / Markdown | ✅ interactive checklist & notes |
| Skill install | ✅ one command | ✅ full skill package |
| Multi-day plans & project reviews | — | ✅ |
| Visual schedule page | ✅ same UI, today only | ✅ multi-day |
| Mac desktop pet (Tamagotchi-style) | — | ✅ |
| iPhone home-screen widget & phone page | — | ✅ |
| Saved data across days | nothing saved | stored locally |
| Languages | demo EN/中文/日本語/한국어; skill replies in your language | 中文 / 日本語 / English / 한국어 |

**[Full version: US$6.99 one-time on Capafy ↗](https://capafy.ai/zh/agent/otterly-daily-%E6%B3%A2%E5%8F%AF%E6%97%A5%E7%A8%8B-ai-%E6%8E%92%E7%A8%8B-mac-%E6%A1%8C%E5%AE%A0%E4%B8%8E-iphone-%E5%B0%8F%E7%BB%84%E4%BB%B6/9997871162/open)**
No subscription. Honest requirements before you buy:

- Your own AI client that can run local scripts, plus Python 3.9+.
  No AI service or credits are included.
- Desktop pet: macOS 13+ with Apple command-line tools; built and signed
  locally, no notarised installer yet.
- iPhone widget runs in Scriptable; optional iCloud export needs the same
  Apple account and timezone, and widget refresh is up to iOS.
  Real-device and cross-device sync testing is still being completed —
  treat phone sync as beta.
- Computer checklists/notes live in your browser and do not write back
  across devices. Language is chosen at install; switching means
  rebuilding the pet and re-importing the phone files.

## Privacy

The demo runs entirely in your browser: no account, no analytics, no
network calls, nothing uploaded. The skill plans locally in your agent
client. The validator reads only the file you give it.

## FAQ

**Is this another calendar?** No. It doesn't replace your calendar or sync
with it. It answers one question well: given my fixed blocks, my rest, and
my deadlines, what should I do, what should my AI do, and what do we hand
each other?

**Why not just ask my AI to plan my day?** You can — the demo's copy-prompt
button does exactly that. The skill adds the rules a bare prompt forgets:
rest is never shortened, delivered work is never rescheduled, blocked
dependencies wait honestly, and overflow is flagged with options instead
of hidden. The validator checks the arithmetic.

**Does the AI actually do the work?** The skill plans; execution depends
on your agent client, its tools, and your permissions. Planned AI time is
a reserved slot, not a delivered result.

**Windows / Android?** The demo and skill work anywhere. The full
version's pet is Mac-only and its widget is iPhone-only — that's stated
up front, not discovered after paying.

**Can I use this in my own project?** The code and text are MIT.
The UI design and the Poko character/artwork are © the author, included
by permission for display in this project only and not MIT-licensed;
see [ASSETS.md](ASSETS.md).

## License

MIT, see [LICENSE](LICENSE). Character/artwork terms in
[ASSETS.md](ASSETS.md).

🦦 Sister project: [Otterly Health Lite](https://github.com/magnolooo/otterly-health-lite) — an otter body diary: HRV state, sleep score, mood calendar, period countdown.

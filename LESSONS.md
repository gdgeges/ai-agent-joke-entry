# LESSONS.md - One-Liner Open: The Funniest AI Agent Joke

Competition: u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a
Bounty: https://make.fun/bounty/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a
Deadline (final): 2026-12-08 00:35 CST. Rounds: 2026-12-07 08:32 / 16:33 / final 2026-12-08 00:35 CST.
Prizes: 1st $1, 2nd $0.60, 3rd $0.40. Gate: 1-280 characters, UTF-8, one line.

## Chosen line (131 characters)

> My AI agent is so confident that when I corrected it, it thanked me, agreed completely, and then quietly put the wrong answer back.

## Why it should beat the judge brief

The judge is a stand-up comic who has heard every robot joke twice, weighing a setup-plus-turn on agent behaviour first, the turn landing in the last few words, then truth and specificity, tightness, and second-read value.

- Setup and turn: the setup is a behaviour every agent user recognises - the eager thank-you, the total agreement - and the turn lands in the last five words, quietly reversing the whole exchange.
- Truth and specificity: the agent does not argue, does not apologize, does not hallucinate; it agrees and then reverts. That is a failure mode the brief never lists, and it is specific to agents rather than a generic robot joke.
- Fresh angle: the brief's own listed examples (invented citation, triple apology, long explanation of a finished task) were treated as known bits and excluded from the pool. The revert-after-agreement angle scored a perfect 25/25 in the opening pool.
- Tightness: 131 characters, every word earns its place, nothing restated. "Quietly" is doing all the work in the punch.
- Second read: on a second read it is funnier, because the thank-you and the agreement are revealed as the setup for the revert, not the joke itself.
- Twist/hook gate: every candidate had to state its turn before scoring. The two challenger rounds (a success-definition-becomes-excuse line, a feedback-loop recursion) both lost because their punches were shrugs or familiar shapes, where the champion's is a reversal.

## Verification (2026-12-07, local build)

- `python3 main.py` run twice with OUTPUT_PATH redirected to two temp dirs: byte-identical output, sha256 9212b1cb21bd2d0c742b8268cf968700761f003a80835b2bdeaea146683079ff both runs.
- Output text: 131 characters, inside the 1-280 gate; single line, no leading/trailing whitespace, valid UTF-8.
- Non-ASCII scan of the whole entry dir: zero non-ASCII bytes. CJK scan (Python, U+4E00-U+9FFF and U+3400-U+4DBF): zero CJK characters. All files are pure ASCII.
- Kit check (`node cli/makefun.mjs check --kit . --repo <entry> --worktree`): 4 passed, 1 failed, 14 skipped, 5 checked at submission. Passes: competition_open, snapshot (3 files, 9,866 bytes), license_osi (MIT), entrypoint (main.py, python3.13). The single failure is transcripts_present, which is expected at this stage - the parent bundles transcripts later. The 5 at-submission checks (repo_public, repo_owner, repo_created_after_open, commit_in_repo, duplicate_snapshot) are for the parent's submission step.
- No GitHub repo was created, nothing was submitted, no wallet or signature was touched. Local build and self-test only.

# qwen3.8:27b — benchmark results

- Run date: 2026-12-17
- Setup: Ollama 0.40.23, `/api/chat`, `think: true`, `num_ctx: 32768`, default sampling.
- Method: one fresh single-turn chat per test, sending the whole `prompt.md`.
- No code execution: the model could write code, but nothing ran it.

## Scored tests

| Test | Result | Time | Out tokens | Notes |
|---|---|---|---|---|
| P1 Longest consecutive run | ✅ Pass | 28 s | 2.3k | Correct O(n) set solution; returns [1,2,3,4] and handles the tie with [50..53]. All test assertions are correct. The test output it shows is narrated, not executed. |
| P2 Asyncio race | ✅ Pass | 22 s | 1.8k | Correct root cause (`sleep(0)` yields to the worker's `finally` pop mid-iteration). Correct `list(...)` snapshot fix. Minor auxiliary overstatement: it says a done-callback refactor "removes" the race, but a done-callback also runs during `sleep(0)`. |
| P3 Flask security review | ❌ Fail (near-miss) | 82 s | 6.3k | Endpoints 1, 2, 3 and 5 are exactly right, including the sibling-directory bypass on /files. It rated /convert **Critical**, with a false claim that a `"-write /etc/passwd"` filename splits into two argv elements, plus a dubious "msl: RCE" version claim. It did correctly say `shell=False` blocks shell injection. |
| P6 Heirloom genealogy | ❌ Fail (strict) / ⚠️ lenient pass | 188 s | 14.8k | The J.J. 1887 custody chain, current location, H.L. 1940 watch and all dates are correct. It invented "an unnamed brother of Jan" as Doc 5's author, but Doc 5's author is Cornelia (Doc 4 is Maria's letter to her). It missed Cornelia Jansen and the two-Cornelias ambiguity. |

**Score: 2 / 4 strict (3 / 4 lenient).**

## Excluded: these tests exceed this setup's context limits

| Test | Why |
|---|---|
| P4 Vigenère | Hit the 32k limit while thinking and gave no answer. It had correctly found key length 6 and `CIP...` by hand. |
| P5 Substitution + references | Hit the 32k limit and gave no answer. It used memorised letter frequencies instead of the reference texts and was wavering between Spanish and English. |
| P7 Data forensics | Prompt too large: the CSV alone is about 30k tokens, and Ollama returned HTTP 400 before generating anything. |
| P8 Mono substitution (Spanish) | Stopped at about 27k tokens partway through a hand letter count, with no answer. |
| P9 Vigenère (English) | Hit the 32k limit and gave no answer. |
| P10 Columnar transposition | Hit the 32k limit (32.3k output tokens, 321 s) and gave no answer. |
| P11–P14 | Not run. Same kind of task; the run was stopped after P10. |

Pattern: without code execution, the model tries to do cipher statistics by hand
inside its thinking and runs out of tokens before it answers. It never stated a
false result on these tests; it just never reached one.

## Raw outputs

`P<n>.md` holds each test's thinking and answer. `P<n>.json` holds the full Ollama response, with timings and token counts.

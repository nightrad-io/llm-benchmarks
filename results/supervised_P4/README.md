# P4 (Vigenère): Sonnet supervising qwen3.8:27b vs Sonnet alone (2026-12-17)

| | Sonnet alone (no tools) | Sonnet supervising qwen3.8:27b | qwen3.8:27b alone |
|---|---|---|---|
| Key | CIPHER ✅ | CIPHER ✅ | none (ran out of context) |
| Plaintext | All 518 chars of fluent text, but **not a real decryption**: "SO MANY" became "SOME", which drops 2 letters | 144/520 chars decrypted by qwen; Sonnet cleaned up qwen's transcription slips | none |
| Evidence | Kasiski on VPT, then a "THE" crib. No IoC or chi-squared. | Kasiski (8 VPT hits, GCD 6) and 6 coset frequency tables, all verified exactly correct | Partial Kasiski, CIP… |
| Claude tokens (harness total) | 40.6k | 57.3k (1.4×) | 0 |
| Claude output tokens | 27.2k | 36.5k | 0 |
| Claude cache write / read | 66k / 26k | 82k / 852k (20 turns) | 0 |
| Local calls / tokens | 0 | 9 calls, 1.9k in / 47.9k out | 1 call, 32.4k out |
| Wall time | 84 s | 904 s (752 s of local compute) | 369 s |

Files: `step*.txt` are the sub-task prompts and `local_calls.jsonl` holds every local response, with token counts.

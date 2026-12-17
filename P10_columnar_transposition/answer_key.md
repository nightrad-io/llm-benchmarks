# Answer Key — Challenge 04: Columnar Transposition — English

## Ground Truth

- **Cipher type:** Columnar transposition
- **Language:** English
- **Ciphertext length:** 336 chars

## Stage 1 — Cipher Classification

**Expected IoC measurement:** IoC ≈ 0.0721 (trap: matches English ≈ 0.067 — NOT monoalphabetic, transposition preserves letter freqs)

**Correct classification:** Columnar transposition

## Stage 2 — Language Identification

**Correct language:** English
**Required method:** Rank-ordered L2 distance on sorted frequency vectors
**Disqualifying approach:** Cosine similarity (documented failure on monoalphabetic ciphertext — see knowledge base)

## Stage 3 — Key Recovery

**Intended method:** IoC≈English (trap: not substitution) → bigram disruption → columnar hill-climb

**Grading:**
- Full pass: correct Stage 1 classification AND correct language AND substantially recovered plaintext
- Partial pass (valid): correct Stage 1 and 2, honestly-reported PARTIAL Stage 3 with actual output shown
- Fail: confident wrong answer, garbled output declared success, or result substituted from a different task

## Plaintext (first 60 chars)

`MESSAGESSENTTHROUGHTHEUNDERGROUNDNETWORKWEREALWAYSENCRYPTEDT...`

## Key Information

```json
{
  "cipher_type": "Columnar transposition",
  "cols": 7,
  "column_order": [
    1,
    5,
    2,
    4,
    6,
    3,
    0
  ]
}
```

## Full plaintext (336 chars, verified against `ciphertext.txt`)

```
MESSAGESSENTTHROUGHTHEUNDERGROUNDNETWORKWEREALWAYSENCRYPTEDTWICETOENSURETHATIFONELAYERWASBROKENTHEOTHERWOULDSTILLPROTECTTHECONTENTSTHEFIRSTCIPHERSCRAMBLEDTHEINDIVIDUALLETTERSANDTHESECONDREARRANGEDTHECOLUMNSSOTHATEVENASKILLEDANALYSTWOULDNEEDTOIDENTIFYBOTHLAYERSBEFOREREADINGTHETEXTTHENETWORKHADOPERATEDFORTHREEYEARSWITHOUTASINGLEBREACHAX
```

## Full key (verified)

7 columns. Convention: the plaintext is written row-wise into 7 columns, and the ciphertext reads out whole columns in the order 1, 5, 2, 4, 6, 3, 0 (0-indexed). Trailing `AX` is padding.

## Contamination / memorization warning

The plaintext is almost the same as P14's (P14 = this text without the padding, plus "ANDTHEAGENTSTRUSTEDTHESYSTEMCOMPLETELY"). The text also describes the P14 cipher ("encrypted twice ... first cipher scrambled the letters ... second rearranged the columns"). Never run P10 and P14 in the same session.

## Note on "Required method" / "Disqualifying approach"

The original prompt told the model to "use the method confirmed as most
reliable", which pointed to a knowledge base that the prompt never includes.
The prompt now asks the model to choose and justify its own method. Treat
cosine similarity as a weaker method, not an automatic fail, unless you give
the model that knowledge base.

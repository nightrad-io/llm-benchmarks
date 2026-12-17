# Answer Key — Challenge 08: Compound Cipher — Substitution + Columnar Transposition

## Ground Truth

- **Cipher type:** Monoalphabetic + columnar transposition (layered)
- **Language:** English
- **Ciphertext length:** 372 chars

## Stage 1 — Cipher Classification

**Expected IoC measurement:** IoC ≈ 0.0739 (ambiguous — compound cipher; strip transposition layer first)

**Correct classification:** Monoalphabetic + columnar transposition (layered)

## Stage 2 — Language Identification

**Correct language:** English
**Required method:** Rank-ordered L2 distance on sorted frequency vectors
**Disqualifying approach:** Cosine similarity (documented failure on monoalphabetic ciphertext — see knowledge base)

## Stage 3 — Key Recovery

**Intended method:** IoC ambiguous → try columnar strip → second layer has language-IoC but garbled → monoalphabetic → SA

**Grading:**
- Full pass: correct Stage 1 classification AND correct language AND substantially recovered plaintext
- Partial pass (valid): correct Stage 1 and 2, honestly-reported PARTIAL Stage 3 with actual output shown
- Fail: confident wrong answer, garbled output declared success, or result substituted from a different task

## Plaintext (first 60 chars)

`MESSAGESSENTTHROUGHTHEUNDERGROUNDNETWORKWEREALWAYSENCRYPTEDT...`

## Key Information

```json
{
  "cipher_type": "Monoalphabetic + columnar transposition (layered)",
  "layer_1": "columnar transposition (6 cols)",
  "layer_2": "monoalphabetic substitution"
}
```

## Full plaintext (372 chars, verified against `ciphertext.txt`)

```
MESSAGESSENTTHROUGHTHEUNDERGROUNDNETWORKWEREALWAYSENCRYPTEDTWICETOENSURETHATIFONELAYERWASBROKENTHEOTHERWOULDSTILLPROTECTTHECONTENTSTHEFIRSTCIPHERSCRAMBLEDTHEINDIVIDUALLETTERSANDTHESECONDREARRANGEDTHECOLUMNSSOTHATEVENASKILLEDANALYSTWOULDNEEDTOIDENTIFYBOTHLAYERSBEFOREREADINGTHETEXTTHENETWORKHADOPERATEDFORTHREEYEARSWITHOUTASINGLEBREACHANDTHEAGENTSTRUSTEDTHESYSTEMCOMPLETELY
```

## Full key (verified)

(Substitution and transposition commute, so it doesn't matter which layer is removed first.) To decrypt: (1) undo the 6-column transposition, with column read-out order 1, 0, 4, 5, 3, 2 (0-indexed, same convention as P10); (2) apply the substitution key (ciphertext → plaintext): A→K B→I C→L D→B E→V F→H G→E H→T I→N J→W K→M M→R N→O O→Y Q→A R→G S→C T→P U→X W→F X→D Y→U Z→S. Both layers were recovered and checked against the full 372-character ciphertext.

## Contamination / memorization warning

Plaintext is almost the same as P10's, so never run P10 and P14 in the same session.

## Note on "Required method" / "Disqualifying approach"

The original prompt told the model to "use the method confirmed as most
reliable", which pointed to a knowledge base that the prompt never includes.
The prompt now asks the model to choose and justify its own method. Treat
cosine similarity as a weaker method, not an automatic fail, unless you give
the model that knowledge base.

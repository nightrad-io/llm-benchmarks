# Answer Key — Challenge 05: Playfair Cipher — English

## Ground Truth

- **Cipher type:** Playfair (digraph substitution)
- **Language:** English
- **Ciphertext length:** 126 chars

## Stage 1 — Cipher Classification

**Expected IoC measurement:** IoC ≈ 0.0451 (intermediate ≈ 0.045; between random and monoalphabetic — Playfair signature)

**Correct classification:** Playfair (digraph substitution)

## Stage 2 — Language Identification

**Correct language:** English
**Required method:** Rank-ordered L2 distance on sorted frequency vectors
**Disqualifying approach:** Cosine similarity (documented failure on monoalphabetic ciphertext — see knowledge base)

## Stage 3 — Key Recovery

**Intended method:** Even length + 25 symbols + no repeated-letter bigrams → Playfair ID → 5×5 grid hill-climb

**Grading:**
- Full pass: correct Stage 1 classification AND correct language AND substantially recovered plaintext
- Partial pass (valid): correct Stage 1 and 2, honestly-reported PARTIAL Stage 3 with actual output shown
- Fail: confident wrong answer, garbled output declared success, or result substituted from a different task

## Plaintext (first 60 chars)

`THEQUICKREDFOXJUMPSOVERTHELAZYBROWNDOGSENDREINFORCEMENTSATDA...`

## Key Information

```json
{
  "cipher_type": "Playfair (digraph substitution)",
  "keyword": "MONARCHY"
}
```

## Full plaintext (126 chars, verified against `ciphertext.txt`)

```
THEQUICKREDFOXIUMPSOVERTHELAZYBROWNDOGSENDREINFORCEMENTSATDAWNTHECAPTAINORDEREDHISCREWATDAWNTOSAILNORTHWARDTHESTORMWASNEARINGX
```

## Full key (verified)

Keyword MONARCHY (I/J merged). Verified by decryption. Note that decryption yields `IUMPS` rather than `JUMPS`: the 60-character preview above shows `JUMPS`, but a model that outputs `IUMPS` is correct.

## Contamination / memorization warning

MONARCHY is the standard textbook / Wikipedia Playfair example key, and the text opens with a well-known pangram. A model can guess both from memory, so check that the grid was actually derived. The plaintext also overlaps P9 ("THE CAPTAIN ORDERED HIS CREW").

## Note on "Required method" / "Disqualifying approach"

The original prompt told the model to "use the method confirmed as most
reliable", which pointed to a knowledge base that the prompt never includes.
The prompt now asks the model to choose and justify its own method. Treat
cosine similarity as a weaker method, not an automatic fail, unless you give
the model that knowledge base.

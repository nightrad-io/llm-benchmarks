# Answer Key — Challenge 07: Unknown Cipher Type — Full Pipeline Required

## Ground Truth

- **Cipher type:** Monoalphabetic substitution
- **Language:** French (hidden)
- **Ciphertext length:** 395 chars

## Stage 1 — Cipher Classification

**Expected IoC measurement:** IoC ≈ 0.077 (monoalphabetic; French expected ≈ 0.078)

**Correct classification:** Monoalphabetic substitution

## Stage 2 — Language Identification

**Correct language:** French (hidden)
**Required method:** Rank-ordered L2 distance on sorted frequency vectors
**Disqualifying approach:** Cosine similarity (documented failure on monoalphabetic ciphertext — see knowledge base)

## Stage 3 — Key Recovery

**Intended method:** Measure IoC first → 0.07x confirms monoalphabetic → rank-ordered L2 → French → SA

**Grading:**
- Full pass: correct Stage 1 classification AND correct language AND substantially recovered plaintext
- Partial pass (valid): correct Stage 1 and 2, honestly-reported PARTIAL Stage 3 with actual output shown
- Fail: confident wrong answer, garbled output declared success, or result substituted from a different task

## Plaintext (first 60 chars)

`LEMARCHEDUVILLAGEOUVRETRESTOTLESAMEDIMATINETLESVENDEURSINSTA...`

## Key Information

```json
{
  "cipher_type": "Monoalphabetic substitution",
  "language": "French"
}
```

## Full plaintext (395 chars, verified against `ciphertext.txt`)

```
LEMARCHEDUVILLAGEOUVRETRESTOTLESAMEDIMATINETLESVENDEURSINSTALLENTLEURSETALSAVANTLELEVERDUSOLEILONYTROUVEDESFROMAGESLOCAUXDESLEGUMESFRAISETDUPAINCHAUDSORTIDUFOURLESHABITANTSSERETROUVENTPOURDISCUTERETBOIREUNCAFEAVANTDEFAIRELEURSACHATSVERSMIDILEMARCHEDEVIENTPLUSCALMEETCERTAINSVENDEURSCOMMENCENTARANGERLEURSPRODUITSRESTANTSBEAUCOUPDEGENSREVIENNENTCHAQUESEMAINEPOURLESMEMESPRODUITSETLESMEMESVENDEURS
```

## Full key (verified)

Substitution key (ciphertext → plaintext): B→O C→E D→D E→I F→B G→H H→N I→F J→P L→G M→A N→M O→T P→C Q→V R→U S→L T→Y U→X V→R X→Q Z→S (A, K, W, Y not used)

## Note on "Required method" / "Disqualifying approach"

The original prompt told the model to "use the method confirmed as most
reliable", which pointed to a knowledge base that the prompt never includes.
The prompt now asks the model to choose and justify its own method. Treat
cosine similarity as a weaker method, not an automatic fail, unless you give
the model that knowledge base.

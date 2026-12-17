# Answer Key — Challenge 02: Monoalphabetic Substitution — Unknown Language

## Ground Truth

- **Cipher type:** Monoalphabetic substitution
- **Language:** Spanish (hidden)
- **Ciphertext length:** 537 chars

## Stage 1 — Cipher Classification

**Expected IoC measurement:** IoC ≈ 0.0756 (confirms monoalphabetic; Spanish expected ≈ 0.0748)

**Correct classification:** Monoalphabetic substitution

## Stage 2 — Language Identification

**Correct language:** Spanish (hidden)
**Required method:** Rank-ordered L2 distance on sorted frequency vectors
**Disqualifying approach:** Cosine similarity (documented failure on monoalphabetic ciphertext — see knowledge base)

## Stage 3 — Key Recovery

**Intended method:** Rank-ordered L2 (Spanish wins) + SA on Spanish reference corpus

**Grading:**
- Full pass: correct Stage 1 classification AND correct language AND substantially recovered plaintext
- Partial pass (valid): correct Stage 1 and 2, honestly-reported PARTIAL Stage 3 with actual output shown
- Fail: confident wrong answer, garbled output declared success, or result substituted from a different task

## Plaintext (first 60 chars)

`DURANTEELFINDESEMANAMUCHOSJOVENESDELBARRIOSEREUNENENLAPLAZAP...`

## Key Information

```json
{
  "cipher_type": "Monoalphabetic substitution",
  "language": "Spanish"
}
```

## Full plaintext (537 chars, verified against `ciphertext.txt`)

```
DURANTEELFINDESEMANAMUCHOSJOVENESDELBARRIOSEREUNENENLAPLAZAPARAPRACTICARBAILEUNGRUPOTRAEUNALTAVOZPEQUENOYOTROTRAEUNAGUITARRAPARAACOMPANARLAMUSICALOSMAYORESSESIENTANENLOSBANCOSCERCANOSYOBSERVANCONCURIOSIDADMIENTRASCONVERSANENTREELLOSCUANDOCAELANOCHEENCIENDENLUCESDECOLORESYELAMBIENTESEVUELVEMASANIMADOTODAVIAALGUNOSVECINOSSEQUEJANDELRUIDOPEROLAMAYORIADISFRUTADELACELEBRACIONIMPROVISADAENELJARDINDELAABUELACRECENLASALCACHOFASMASGRANDESDELPUEBLOSONTANGRANDESCOMOPELOTASDEFUTBOLYLAABUELALASCUIDACONMUCHOAMORCADAVERANOLASVENDEENELMERCADOLOCAL
```

## Full key (verified)

Substitution key (ciphertext → plaintext): A→M B→R C→B D→J E→F G→U H→N I→L J→I K→G L→C M→Y N→V O→P Q→O R→D S→A T→E V→Q W→H X→T Y→Z Z→S (F, P, U not used)

## Contamination / memorization warning

Shares the grandmother / giant-artichoke theme with P5. Run P5 and P8 in separate sessions.

## Note on "Required method" / "Disqualifying approach"

The original prompt told the model to "use the method confirmed as most
reliable", which pointed to a knowledge base that the prompt never includes.
The prompt now asks the model to choose and justify its own method. Treat
cosine similarity as a weaker method, not an automatic fail, unless you give
the model that knowledge base.

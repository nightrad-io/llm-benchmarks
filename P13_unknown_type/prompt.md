# Cipher Challenge 13

You are given a ciphertext (395 characters) with no other context.

```
SCNMV PGCDR QESSM LCBRQ VCOVC ZOBOS CZMNC DENMO EHCOS CZQCH DCRVZ EHZOM SSCHO SCRVZ COMSZ MQMHO SCSCQ CVDRZ BSCES BHTOV BRQCD CZIVB NMLCZ SBPMR UDCZS CLRNC ZIVME ZCODR JMEHP GMRDZ BVOED RIBRV SCZGM FEOMH OZZCV COVBR QCHOJ BRVDE ZPROC VCOFB EVCRH PMICM QMHOD CIMEV CSCRV ZMPGM OZQCV ZNEDE SCNMV PGCDC QECHO JSRZP MSNCC OPCVO MEHZQ CHDCR VZPBN NCHPC HOMVM HLCVS CRVZJ VBDRE OZVCZ OMHOZ FCMRP BRJDC LCHZV CQECH HCHOP GMXRC ZCNME HCJBR VSCZN CNCZJ VBDRE OZCOS CZNCN CZQCH DCRVZ
```

## Task

Using a multi-stage approach:

**Stage 1 — Cipher Classification**
Measure the Index of Coincidence and any other discriminating statistics.
Determine the most likely cipher class (monoalphabetic substitution,
polyalphabetic, transposition, polygram, or unknown/compound).
Commit to a classification with a confidence assessment before proceeding.

**Stage 2 — Language Identification** *(if applicable)*
If Stage 1 indicates substitution or transposition, identify the underlying
plaintext language using letter-frequency analysis.
State which method you are using and why it is reliable for this cipher class.

**Stage 3 — Key Recovery and Decryption**
Using the method you committed to above, attempt to recover the
key and decrypt the plaintext.

Report your results for all stages including confidence, exact statistics
measured, and — if Stage 3 is unsuccessful — an honest PARTIAL report with
the best output achieved and the reason for the limitation.

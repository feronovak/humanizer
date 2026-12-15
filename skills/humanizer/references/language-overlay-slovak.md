---
name: language-overlay-slovak
description: Slovak-specific pattern maps, inverts, and tells. Loaded by SKILL.md (Other languages and mixed drafts) when the text is Slovak.
status: heuristic (no Kobak-equivalent Slovak corpus study exists; treat as starting hypothesis)
author: F. Novak (humanizer v2.5.0)
extensible_to: Czech (high overlap), Polish (medium), Hungarian (low — different morphology)
---

# Language overlay: Slovak

The patterns in SKILL.md are English-tuned. For Slovak text, apply them with these adjustments. Pattern numbers (§) refer to SKILL.md. *(Heuristic, not corpus-validated — no equivalent of Kobak et al. exists for Slovak yet. Treat as starting hypotheses, not verdicts.)*

**Quotations:** Slovak direct quotes use „…“ (low-high). Copy every quotation character by character, including its „ “ delimiters and any dash or punctuation inside it. Never convert „…“ to "…" or the reverse inside a quote.

**Maps directly:**

- **§1 Not X but Y** — *Nielenže..., ale aj...; Nie je to len o..., je to o...; Nejde len o..., ide o...*
- **§4 Staged run-up before the point** — filler openers: *Je dôležité poznamenať, že...; V dnešnej dobe...*; run-ups: *Poďme sa na to pozrieť; Tu je to podstatné:; Úprimne?*; wordy filler: *S cieľom dosiahnuť...* (keep the purpose, say it plainly)
- **§6 Forced triads** — maps directly
- **§11 Overused AI words** (Slovak equivalents): *vyzdvihuje, podčiarkuje, predstavuje, tvorí, neúnavný, mimoriadny, kľúčový, prelomový, fascinujúci, neoceniteľný, nenahraditeľný*
- **§12 Inflated significance** — *predstavuje míľnik, znamená zlom, kľúčový moment, prelomový, výrazne formuje, neoddeliteľná súčasť, zohráva dôležitú úlohu*; upbeat closing predictions: *Budúcnosť vyzerá sľubne; Pred nami sú vzrušujúce časy; Pokračujeme v ceste za excelentnosťou*
- **§14 Shallow -ing phrases** — Slovak transgressives: *zdôrazňujúc, ukazujúc, podčiarkujúc, odrážajúc, prispievajúc k*; relative and participle tails: *, čo podčiarkuje / odráža…*; *, čím zdôrazňuje / prispieva k…*
- **§15 Sales language** — *pôvabný, prekrásny, jedinečný, mimoriadny, fascinujúci, výnimočný, v srdci, dych berúci, očarujúci*
- **§17 Avoiding is, are, and has** — Slovak replaces *je/sú/má* with *predstavuje, slúži ako, tvorí, znamená, zastáva úlohu, pýši sa, disponuje*. Only these verbs count. Keep idioms that carry meaning, such as *Za tým stojí stratégia* or *Za číslami stoja ľudia*.
- **§21 Chatbot residue** — *Dúfam, že to pomôže!, Samozrejme!, Určite!, Rád pomôžem!, Skvelá otázka!, Máte úplnú pravdu, Ak by ste potrebovali viac...*

**Does not map / inverts:**

- **§19 Decorative headings** — Slovak uses sentence case by default. AI-generated title case (*"Strategické Rokovania A Globálne Partnerstvá"*) is an even stronger tell than in English.
- **§20 Curly quotation marks** — in new Slovak prose, „…“ is the convention and straight "…" is the tell, not curly marks. English curly quotes “…” in Slovak text are a tell too. Existing quotations stay exactly as written (see Quotations above).
- **§8 Dashes as the universal connector** — Slovak uses a spaced en dash " – ", so an em dash "—" is a typographic tell. The same overuse pattern applies to the dash as a universal connector. A spaced hyphen " - " that the writer uses throughout is their dash style: don't convert it. The overuse check still applies.

**Slovak-specific tells (not in SKILL.md):**

- **Conjunction overload at paragraph starts** — *Navyše, Zároveň, Okrem toho, Taktiež, Avšak, V neposlednom rade* opening every other paragraph or sentence. Remove the connector or merge the paragraphs; keep every fact they carried.
- **Genitive noun stacking** — *transformácia digitalizácie procesov modernizácie verejnej správy* (a chain of four or more genitives is an AI signature, but *weak alone*)
- **Anglicism leak in formal text** — *implementácia, optimalizácia, leverage-ovať, deliverable* where native Slovak verbs exist (*zaviesť, vyladiť, využiť*)

**Register:** a persona or brand that writes deliberately polished, upbeat prose keeps that register. Fix concrete tells (chatbot residue, stacked connectors, inflated significance); don't flatten the voice into casual prose.

**For Czech / Polish / Hungarian:** the Slovak overlay is a reasonable starting hypothesis for Czech (similar morphology, same Central European register tells). Polish and Hungarian need their own work — copula behavior, case systems, and conjunction patterns differ enough that direct mapping will misfire.

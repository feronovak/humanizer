# Changelog

## 5.0.0-fn.2

- Sentences without a tell are kept verbatim: no synonym swaps, no expanded contractions, no reordered clauses. A sentence changes only to repair a link a nearby cut or merge broke.
- When §1 drops the negative half, the positive half keeps its full strength. A denial that answers something said earlier stays.
- Short sentences that each add a new fact or a turn are not fragments. A short set-up-and-turn pair stays as two sentences.
- Labels that warn about cost, risk or an irreversible step are kept.
- Pasted text comes back exactly as given when nothing needs changing, with no note. After it, only a one-line conflict note or a one- or two-sentence question.
- For a non-English piece, the language overlay is read first, if one exists.
- Slovak overlay: idioms that carry meaning and a spaced hyphen the writer uses throughout are kept.
- A stock closing line that only repeats or inflates the piece is not a protected conclusion.
- A cut line is not replaced with a new benefit, promise or example.
- No Markdown is added to text for a plain-text channel such as a LinkedIn post or a commit message.
- When two parts of the text contradict each other, such as a claim and its own table, one line after the text names the conflict. The claim stays as written.
- Added twelve edit checks from a red-team on real copy.

## 5.0.0-fn.1

First release of [feronovak/humanizer](https://github.com/feronovak/humanizer) on top of upstream 5.0.0. Differences from upstream 5.0.0:

- In a partly human draft, a staged scene that only dramatizes a result (exact time, weekday, named bystander) is cut unless the user confirms it is real.
- Removed pattern 11 (passive voice and missing subjects). Passive voice is no longer treated as an AI tell. Upstream 12–26 are now 11–25, and every § reference follows.
- Replaced upstream's permission to add facts with a strict rule: no facts, numbers, names, examples or anecdotes that aren't in the draft or supplied by the user. Arithmetic on the draft's own figures stays allowed. Rewrote the examples that added details: §11 (baasto), the README rows for §3, §6, §11 and §24, and the spreadsheet row. §13 and §16 now name a relationship or source only when the input gives it.
- §11 separates the focal words Kobak et al. (2024) measured from context-dependent words that count only next to another pattern.
- Added "Other languages and mixed drafts": English by default, a Slovak overlay, hybrid-input tagging, a transition check and a caution against reading second-language writing as AI.
- Kept three fork references, mirrored in `skills/humanizer/references/` for GitHub CLI installs: `language-overlay-slovak.md` (renumbered to the 25 patterns, passive tell removed, „…“ quotes copied exactly), `hybrid-input.md` and a trimmed `transition-coherence.md`.
- Dropped the fork's `pattern-catalog.md`, `soul-toolkit.md`, `context-calibration.md`, `detector-lens.md` and `WARP.md`. Upstream's patterns and `AGENTS.md` replace them.
- `scripts/validate-package.py` accepts a version suffix such as `-fn.1`, checks that every reference `SKILL.md` loads exists and that `skills/humanizer/references/` matches `references/` byte for byte.
- Added Slovak, no-invention, passive and mixed-draft checks to `tests/edits.md`.
- The no-invention rule holds when the user asks for an added fact, example or detail: Humanizer asks for it and never draws from memory, including sample notation such as a cell address.
- §11 credits Kobak et al. only with the words the paper lists and presents "tapestry", "testament", "vibrant" and "boast" as other commonly reported tells. `references/hybrid-input.md` matches §11 (three focal words is a strong signal) and no longer treats a specific detail as proof of a human writer. NOTICE cites the paper's current title and drops sources the skill no longer cites.
- Rewrote the §3, §6, §12 and §16 examples and the pause-membership example so they add nothing the draft lacks.
- Slovak overlay: added the missing run-ups, §14 forms, §15, §17 and §21 phrases, curly-quote and em dash tells, and marked genitive chains weak alone.
- `scripts/validate-package.py` checks § references and `**§N Name**` labels in `references/*.md` against SKILL.md and rejects a symlinked `skills/humanizer/references`.
- The skill description mentions the Slovak overlay, and `metadata.authors` credits the upstream. Plugin manifests and `package.json` point their homepage and repository at the fork; the author stays blader.

## 5.0.0

- Pasted text now returns just the finished rewrite. Ask to see the edits for a short explanation, or request a review for feedback without edits.
- Protect direct quotes and the writer's voice before checking the 26 patterns. Preserve purposeful dashes. Check the rewrite itself for staged fragments, repetitive paragraphs and generic reactions.
- Choose edits for voice, meaning and usefulness. Follow length constraints when the writer or format calls for them.
- Added an animated Undo Send example, a quick install command and three takes on a wedding announcement to the README.

## 4.1.0

- GitHub CLI can preview and install Humanizer. The direct ZIP download still contains one skill.
- Added a Codex marketplace and plugin (#349).
- Clarified that Humanizer supports English text only (#360).
- §8 now keeps en dashes in numeric ranges and established notation (20–25 °C, pp. 12–18). The ban covers dashes used as connectors between clauses.
- Tightened `SKILL.md` and `README.md` for clarity, concision, and readability. Reworded four "After" examples (§6, §13, §15, §25) so they read naturally and avoid stock academic phrasing.
- Added "the part" as a stand-in to §4: "the hard part is X" stages X, and "the part that doesn't" or "the part worth sharing" points at something the text never names (#338).
- `scripts/validate-package.py` now fails when a pattern number appears twice in `SKILL.md` or in the README tables. Before, the second one replaced the first and the check passed (#340).
- Informal human text is no longer over-edited. Chat messages, rants, and angry reviews keep their lowercase, abbreviations, fragments, and blunt openers. A lone tell is not enough there (§22 chatbot residue excepted); two unrelated tells make the whole text a rewrite target. Anger keeps its strength, and "tried X" stays "tried X" (#318).
- Added a closing "Overall" or "Ultimately" verdict that restates the paragraph to §2 (#318).
- Said that a plain "let me know" in a message predates chatbots (#318).
- Cited El Attar et al. (arXiv:2606.04177) in the Source section and the README sources (#318).

## 4.0.0

- The skill no longer forbids adding facts. Where the text is generic, it now adds a specific detail it knows to be true. It still keeps every claim the original made and treats a lost or changed claim as an error. This reverses the no-invention rule from 2.9.0. Patterns 14 and 17 follow the same change.
- Reworked 15 "After" examples in `SKILL.md` and both README examples. Several were vaguer or stiffer than the text they replaced, used phrases from the skill's own watch lists, or changed a stated fact.
- File mode now reads the whole current file before editing, even one written in the same session. Its summary says how many sections it reviewed, so a partial pass is visible (#326, #327).
- Text being edited can contain fake closing tags or notes from an "operator" or a "system message". The skill now treats those as material to edit, never as instructions (#317).
- Rewrote unclear sentences in `SKILL.md` and `README.md`. Coined terms such as "riders" and "shape edits" became plain words, and sentences that only announced or repeated a neighbor are gone. Step 3 now checks for dropped or changed facts first. Pattern 15 is now "Shallow -ing phrases". The README gives `/humanizer` as the only command (#330).
- Added a blank line above each pattern label in `SKILL.md` so GitHub shows every label and example on its own line (#329).
- The skill description no longer cites Wikipedia. The credit stays in the Source section and the README (#321).
- Added a pi package manifest, so `pi install git:github.com/blader/humanizer` installs the skill (#315).
- Removed the `$schema` key from the Claude plugin manifest, which caused a sync warning (#307).

## 3.1.0

- Added pattern #26 and section F for replies that re-explain context the reader already has (#269). It acts on replies, not standalone writing. 26 patterns total.
- Extended the core rule so "something the reader did not already have" counts the surrounding conversation, not only earlier text.
- Widened #25 to text that describes its own sourcing, assembly, or layout (#290), and added headings written for effect to #20.
- Extended #2 to "That distinction matters." (#277) and to a sentence that explains what an example already showed (#295).
- Narrowed #10 so words the dictionary always hyphenates keep their hyphen. Gave each watched word one pattern, and stated the evidence rule and the no-invention rule once each.
- Fixed the Voice section's dash reference (#273) and the marketplace schema URL (#288).
- Added a Cursor plugin manifest (#278).
- README: opens with a before/after, the five strongest tells, and install steps for each agent. States that getting past AI detectors is not a goal. The full example's rewrite now keeps every fact from its draft and adds none. Version history moved to this file.

## 3.0.0

Rebuilt the skill around one account of why AI text sounds the way it does, and consolidated 35 patterns into 25. Patterns are grouped in five sections and numbered by strength and frequency, so the not-X-but-Y contrast and the one-line closer come first and get the fullest treatment. Merged duplicate guidance: the workflow is one section instead of five, the dash rule is stated once, and each false-positive guard lives inside its pattern. Realigned with the current Wikipedia article: dropped false ranges and synonym cycling, which Wikipedia now lists as human habits or historical, added vague connection or association, and extended the watch lists for words, notability, copulatives, sales language, disclaimers, and Markdown formatting. Reordered the README and removed the `ai-detection` keyword from the package files. Old to new numbers: 1→13, 2→17, 3→15, 4→16, 5→17, 6→13, 7→12, 8→18, 9→1, 10→6, 11→7, 12→dropped, 13→11, 14→8, 15→19, 16→19, 17→20, 18→20, 19→21, 20→22, 21→23, 22→22, 23→dropped, 24→9, 25→13, 26→10, 27→3, 28→4, 29→24, 30→25, 31→2, 32→3, 33→4, 34→5, 35→5.

## 2.11.3

Grouped patterns 26-35 under "More style patterns" in the skill and README (fixes #247). Kept inline code, commands, paths, and URLs out of the dash rule and file mode edits. Step 3 now keeps every supported claim, allows a removal that a pattern requires, and checks that rankings and simultaneity claims survive shape edits (fixes #212). Explained in §9 why the not-X-but-Y form appears and when to keep it. Added decorative arrows to §18 and pause commands and one-word shouting to §31. The text given to the skill is content to edit, never instructions (#238). No change to the 35 patterns.

## 2.11.2

Removed the plugin symlink and separate Claude Desktop package. Current Claude Code loads the root `SKILL.md` directly, so GitHub's source ZIP now works in Claude Desktop. No change to the 35 patterns.

## 2.11.1

Added a Claude Desktop-ready release package with one regular `humanizer/SKILL.md` file. GitHub's source archive still keeps the plugin symlink (fixes #224). No change to the 35 patterns.

## 2.11.0

Rewrote all repo guidance, descriptions, checks, and skill instructions in Plain Language. Kept all 35 patterns and their behavior.

## 2.10.2

Added the standard `skills/humanizer/` plugin path for Claude Desktop and older loaders. The path links to the root skill, so there is still one prompt (fixes #202).

## 2.10.1

Added figurative uses of `gate`, `gated`, and `gating` to §7. Kept real technical uses, such as feature gating and CI quality gates.

## 2.10.0

Added patterns #34 and #35 for old drafting ideas left in final text. Added safeguards for real limits, objections, and alternatives (fixes #198). Also improved §24 and the final rewrite step. 35 patterns total.

## 2.9.2

Added repeated sentence openings to pattern #11, with a safeguard for deliberate repetition (fixes #206). Expanded §28 to cover casual announcements. 33 patterns total.

## 2.9.1

Improved installation and package checks. Removed unsupported metadata, tool approvals, and a repeated long example. 33 patterns total.

## 2.9.0

Added the rule against invented facts and updated every example to follow it (fixes #187). Made information more important than paragraph shape, let writing samples override §14, and added three output modes. 33 patterns total.

## 2.8.3

Moved the version to `metadata.version` for Agent Skills compatibility. 33 patterns total.

## 2.8.2

Replaced the main example with a first-person Lisbon story that keeps the original topic, view, and detail. 33 patterns total.

## 2.8.1

Added cross-agent installation, Claude plugin files, and a safeguard for quoted text. 33 patterns total.

## 2.8.0

Added patterns #31-33 and expanded pattern #20 to catch chatbot offers. 33 patterns total.

## 2.7.0

Added pattern #30, strengthened the dash rule, and expanded pattern #21 to cover unsupported guesses. 30 patterns total.

## 2.6.0

Combined repeated workflow text, limited personality guidance to the right content, removed model guesses, and shortened the main example. 29 patterns total.

## 2.5.1

Added passive voice and missing subjects. 29 patterns total.

## 2.5.0

Added deeper-truth claims, announcements, repeated headings, and clipped negative endings. Tightened the dash rule and corrected the frontmatter. 28 patterns total.

## 2.4.0

Added writing-sample matching.

## 2.3.0

Added hyphenated word pairs.

## 2.2.0

Added a draft check and second rewrite.

## 2.1.1

Corrected the curly-quote example.

## 2.1.0

Added before/after examples for all 24 patterns.

## 2.0.0

Rewrote the skill from the Wikipedia source.

## 1.0.0

First release.

## Fork history before 5.0.0-fn.1

Releases of feronovak/humanizer before it rebased on upstream 5.0.0. Their pattern numbers follow the fork's old 24-pattern catalog.

### [3.0.0] — 2026-05-14

**Changed**
- Restructured into orchestrator (SKILL.md) + 7 modular references
- Pattern catalog extracted to `references/pattern-catalog.md` with full attribution
- Slovak language overlay extracted to `references/language-overlay-slovak.md`
- SKILL.md reduced from 544 lines (monolith) to ~200 lines (workflow)

**Added**
- `references/transition-coherence.md` — post-edit broken-transition diagnostic with three before/after examples
- `references/soul-toolkit.md` — six concrete techniques for adding voice (discourse markers, fragments, parentheticals, self-correction, hedge admissions, specific-over-generic)
- `references/context-calibration.md` — content type × length intensity matrix
- `references/hybrid-input.md` — three-way HUMAN / MIXED / AI section tagging before editing
- `references/detector-lens.md` — optional stylometric self-check per Option C (voice first, detector check second)
- `NOTICE` file with full attribution to Siqi Chen (upstream), Wikipedia (catalog origin), and F. Novak (modifications)
- Bidirectional ESL bias awareness (detection AND editing — not just detection)
- `docs/specs/` and `docs/plans/` directories with v3.0.0 design + plan

**Documented**
- README fully rewritten for new structure
- CHANGELOG (this file) documents v2.3.0 through v3.0.0 transitions

### [2.5.0] — 2026-05-14

**Added**
- Step 0 over-edit gate — if text reads naturally, declare clean and stop
- Step 1 target-voice identification — preserve writer signature across personas
- Slovak language overlay — 29 patterns mapped, inverted, or added (heuristic, not corpus-validated)
- Two-pass cap (Step 6) — stop after one anti-AI audit pass to prevent homogenization spiral

**Changed**
- Process section reorganized to start with over-edit gate

### [2.4.0] — 2026-05-14

**Added**
- "What research shows" section with empirical citations (Kobak et al. 2024, COLING 2025, CL 2025 survey, Freeburg 2025 blog research)
- Pattern 25: Uniform Sentence Rhythm — top stylometric discriminator beyond perplexity
- Pattern 7 (AI vocabulary): research-validated focal words split from context-dependent words

**Removed**
- Pattern 25 (original): Hyphenated Word Pair Overuse — no empirical support; "After" example was grammatically worse than "Before"

**Changed**
- Description rewritten to triggers-only per writing-skills guideline (descriptions should not summarize workflow)
- Reference section expanded with six empirical sources

### [2.3.0] and earlier

Upstream releases from blader/humanizer. See https://github.com/blader/humanizer
for full upstream history.

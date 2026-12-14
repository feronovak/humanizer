---
name: transition-coherence
description: Post-edit check for broken connective tissue. Loaded by humanizer SKILL.md (Other languages and mixed drafts) during step 3, after sentences were cut, merged or moved.
author: F. Novak (humanizer v3.0.0)
license: MIT
---

# Transition coherence check

Rewriting sentence N can break the link to N-1 or N+1: a pronoun without an antecedent, a dangling "therefore", an orphaned "and finally". SKILL.md steps 3 and 4 already cover reading aloud, quotations, conclusions, arithmetic and lost information. This checklist covers only the links between sentences.

## Checklist

Re-read each edited paragraph end to end. For each sentence, ask:

1. **Antecedent.** Does every "this", "that", "it", "these", "they" still point at something? Did the edit delete the noun it referred to?
2. **Connector.** Did a "therefore", "similarly", "however" or "additionally" survive while its anchor sentence was cut or rewritten?
3. **List rhythm.** Did shortening a list leave a dangling "and finally" or "lastly", or a neighboring sentence that still runs in threes?
4. **Tense and number.** Did the edit shift tense or singular/plural without updating the rest of the paragraph?

## Fixes

- **Orphaned antecedent** → restore the referent, or fold the next sentence into the first.
- **Dangling connector** → delete the connector, or restore the setup sentence.
- **Broken list rhythm** → match the list lengths, or rewrite as prose.

A fix joins what the draft already says. It never adds a fact to bridge the gap.

## Example

**After a first edit (significance inflation removed):**
> The Statistical Institute of Catalonia was established in 1989. This initiative was part of a broader movement across Spain to decentralize administrative functions.

"This initiative" pointed at the deleted "pivotal moment" clause.

**Fix:**
> The Statistical Institute of Catalonia was established in 1989 as part of a broader movement across Spain to decentralize administrative functions.

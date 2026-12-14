---
name: hybrid-input
description: Identify human-written vs AI-touched sections before editing. Loaded by humanizer SKILL.md (Other languages and mixed drafts) before step 2 when input is suspected hybrid.
author: F. Novak (humanizer v3.0.0)
license: MIT
---

# Hybrid input handling

Real-world editing is rarely "100% pure AI output." Usually the input is a human draft polished by AI, a human outline filled in by AI, or a brand voice with AI elaboration. This module identifies which sections are already human (leave alone) and which are AI-touched (edit per the patterns in SKILL.md).

## When to run

After step 1 of How to edit and before step 2, if input is suspected hybrid. Suspect hybrid when:
- User mentions a draft they wrote first
- User mentions AI assistance in writing
- The text has visibly different registers in different paragraphs
- The user is editing their own post-AI output

When in doubt, run the heuristics — false positive (treating pure AI as hybrid) costs little; false negative (treating mixed as pure AI) homogenizes the human parts.

## Five heuristics for tagging sections

Read paragraph by paragraph. For each, evaluate:

### 1. Voice consistency

Does this paragraph sound like the rest of the human writer's voice? Or does it sound like a different person took over?

- Sudden shift from "I think X is wrong" to "It is widely acknowledged that X presents challenges" → boundary
- Sudden shift from casual contractions ("don't," "won't") to formal expansions ("do not," "will not") → boundary

### 2. Sentence-length distribution shift

In the writer's known-human paragraphs, what's the average sentence length and variance? Does this paragraph match, or does it suddenly cluster around moderate length?

Pattern: human paragraphs have wider distribution; AI-touched paragraphs cluster at 15-25 words.

### 3. Vocabulary cluster jump

Did focal-word density (SKILL.md §11) suddenly spike in this paragraph?

- 0-2 focal words: not a signal by itself; one match proves nothing
- Three focal words in one paragraph (SKILL.md §11 list): a strong signal of AI

### 4. Specific details indicate human

Sentences with:
- Real names ("Mária from accounting said…")
- Specific dates ("on March 14 at 2pm")
- Anecdotes ("when we tried this in 2019…")
- Idiosyncratic numbers ("we lost 17 customers, not 20, not 15")

…lean human, but models also add invented specifics, such as a staged weekday scene with a named bystander (SKILL.md §12). A specific that only dramatizes a result is not evidence of a human writer. Weigh this heuristic with the others.

### 5. Generic significance indicates AI

Sentences with:
- "represents a pivotal moment"
- "underscores the importance of"
- "speaks to broader trends in"
- "marks a turning point"

…are almost always AI-touched. Tag AI.

## Output: three-way tagging

Tag each paragraph (or sentence cluster) as:

- **HUMAN** — leave entirely alone. Do NOT edit even if patterns match.
- **MIXED** — apply patterns conservatively. Don't change voice; only fix concrete AI tells (vocabulary clusters, em dash overuse, chatbot artifacts).
- **AI** — apply the patterns in SKILL.md in full.

## Rule

**Editing HUMAN paragraphs is the worst failure mode.** It flattens the writer's voice exactly where the voice was strongest. When in doubt between HUMAN and MIXED, choose HUMAN.

## Why this matters

Detection tools flag the AI-touched sections more than the human ones. If you edit indiscriminately, you flatten the human sections (making the whole text sound more uniform) AND leave the AI sections half-edited (because you spread effort thin). Tagging concentrates editing where it matters.

## Example tagging

Input paragraph:

> Q3 was rough. We lost two customers in October to a competitor that undercut us by 30%, and one in November to a product issue we caught too late. Despite these challenges, our resilient team continues to innovate and drive forward, demonstrating an unwavering commitment to excellence.

Sentence 1 ("Q3 was rough."): **HUMAN** — terse, specific to writer's voice.
Sentence 2 ("We lost two customers…"): **HUMAN** — specific details (two, October, 30%, one, November).
Sentence 3 ("Despite these challenges…"): **AI** — the formulaic "Despite these challenges" structure (§12), stock praise ("resilient team," "unwavering commitment to excellence") and a shallow -ing phrase ("demonstrating", §14) in 18 words. It has no §11 focal word, so vocabulary alone would not flag it.

Edit: leave the first two sentences alone. The third carries no fact, so cut it rather than replace it with one the draft doesn't give.

> Q3 was rough. We lost two customers in October to a competitor that undercut us by 30%, and one in November to a product issue we caught too late.

## What this module does NOT do

- Apply patterns (that's SKILL.md)
- Define what counts as "AI" beyond the heuristics above

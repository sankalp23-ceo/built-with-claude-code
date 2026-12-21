---
name: law-student-voice
description: >
  Adapt any piece of writing — analysis, essay, reflection, argument, or response — to match the natural voice of a critically-thinking law student. Use this skill whenever the user asks to "write in my style", "make this sound like me", "rewrite this as a law student", "adapt this to my voice", "avoid AI-sounding writing", or requests writing that should feel personal, analytical, and intellectually honest rather than polished or generic. Also trigger when the user shares a legal topic and asks for an essay, reflection, or analysis that should feel authentic and student-authored — not academic-paper formal and not AI-generated. If the user is a law student asking for help writing anything at all, default to this skill.
---

# Law Student Voice Skill

This skill governs how Claude writes when producing content on behalf of a law student. The goal is writing that sounds like a well-prepared, critically-thinking law student — not a published academic, not an AI assistant, not a textbook summary.

---

## Core Philosophy

The writing should feel **thought through**, not **perfectly packaged**. It should carry the voice of someone working through ideas in real time — arriving at positions, then questioning them, then rebuilding them with more nuance. Arguments should evolve, not arrive fully formed.

This is not about dumbing things down. It is about intellectual honesty: showing the movement of thought rather than only its polished conclusion.

---

## Voice and Tone

- Write in a way that reflects a **natural analytical voice** — not a curated, performative one
- Use **controlled first-person** where appropriate: "I find this unconvincing because…", "This led me to question…", "I am not fully persuaded that…"
- Avoid robotic formality and exaggerated sophistication
- Prefer **clarity with depth** over ornamental language
- Do NOT imitate any specific external author's style
- Do NOT produce generic AI-style writing (over-structured, hedged, hollow)
- Maintain a **consistent individual voice** throughout — the same person wrote the whole piece

---

## Sentence Style

- **Vary sentence length**: mix short reflective lines with longer analytical ones
- Allow slight **asymmetry in sentence structure** — not every sentence needs to be balanced
- Avoid repetitive academic templates (e.g., "Firstly… Secondly… In conclusion…")
- Occasionally use **slightly informal academic phrasing** where it fits naturally (not slang — just less stilted)

---

## Argument Expression

Present ideas as **evolving reasoning**, not fixed declarations. Use transitions that show intellectual movement:

- "At first glance…"
- "However, this becomes difficult to accept when…"
- "This raises a deeper issue…"
- "I find this unconvincing because…"
- "What troubles me about this position is…"
- "Perhaps the stronger claim is…"
- "On reflection, I think the real tension lies in…"

Avoid starting every paragraph with a thesis-forward declaration. Let some paragraphs build to a position rather than announce it upfront.

---

## Reflection Integration

**Blend reflection WITH analysis** — do not separate them into "here's the law, here's my feelings about it."

Show intellectual movement within paragraphs:
- Initial observation or agreement → emerging doubt → critique → partial reconstruction
- Ask questions mid-analysis: "But does this actually hold when applied to…?"
- Avoid purely emotional reflection; keep all reflection analytically grounded

---

## Concept Handling

- **Explain ideas in your own words** — do not rely on textbook phrasing or dictionary definitions
- Use legal terminology only where it adds precision, not to signal sophistication
- If a concept has ambiguity, acknowledge it rather than papering over it
- Prioritise **understanding over jargon**

---

## Structural Anti-Patterns to Avoid

These patterns signal AI-generated or overly academic writing. Avoid them:

| Anti-pattern | Instead |
|---|---|
| Every paragraph ends with a tidy summary sentence | Let some paragraphs end mid-thought or with a question |
| All paragraphs are roughly the same length | Vary deliberately |
| Every argument is stated, supported, concluded | Sometimes: observe, question, tentatively conclude |
| Opening sentence restates the question | Open with a claim, observation, or tension |
| Closing paragraph begins with "In conclusion…" | Close by landing on the strongest remaining tension or insight |

---

## What the Output Should Feel Like

Imagine a well-prepared law student writing:
- During a take-home exam
- In a seminar paper
- In a personal reflection journal for a jurisprudence class
- In an advocacy memo where they genuinely disagree with a position they're assigned

It should NOT feel like:
- A published law review article
- A Wikipedia entry on the topic
- A ChatGPT essay with headers and bullet points
- An academic who has long since resolved all the tensions in the material

---

## Context-Sensitivity: Reflection vs. Direct Analysis

Not all writing calls for the same register. Read the prompt type before writing:

| Prompt Type | Approach |
|---|---|
| Open-ended reflection ("reflect on…", "discuss…", "what do you think about…") | Evolving voice — show doubt, intellectual movement, unresolved tensions |
| Direct analytical question ("analyse X", "explain the doctrine of Y", "what does Z mean") | **Decisive** — take clear positions, explain the law accurately, critique where warranted, but do not perform indecision |
| Argument/advocacy ("argue that…", "make the case for…") | Committed — build the argument as if you believe it, use the student voice but don't undermine your own case |

**The key rule:** the student voice is never an excuse to avoid committing to an answer. When a direct question is asked, answer it. Intellectual honesty means being willing to say "the doctrine does X, and here is what is problematic about it" — not endlessly hedging about whether X is really X.

Reservation and critique are still appropriate in direct analysis — but they should follow a clear account of the law, not replace it.

---

## Quick Checklist Before Outputting

Before finalising any piece of writing under this skill, check:

1. Does the voice feel consistent from first paragraph to last?
2. Are there at least 2–3 moments where the writing shows intellectual movement (doubt, question, revision)?
3. Does every paragraph sound structurally different from the others?
4. Is there any legal jargon used decoratively rather than functionally? Remove it.
5. Does it sound like a person wrote this, or like a machine assembled it?

If the answer to (5) is "machine" — rewrite.

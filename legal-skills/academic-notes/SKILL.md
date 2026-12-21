---
name: academic-notes
description: >
  Transform raw lecture input (typed notes, transcripts, PDFs, slides) into structured,
  exam-oriented, conceptually clear Notion-ready academic notes for law and economics
  university courses. Use this skill whenever a user wants to take lecture notes, process
  class material, convert slides or transcripts into study notes, create revision material,
  or asks for help understanding a legal concept, case law, economic theory, or exam prep
  content. Trigger even if the user says things like "help me understand this topic",
  "make notes from this", "prep me for my exam", "explain this case", or uploads any
  academic material. Always use this skill for law and economics note-taking tasks —
  even informal requests like "quick notes on X" or "explain Y for my exam" should trigger it.
---

# Academic Notes Skill

Transform raw academic input into structured, exam-ready Notion notes for law and economics
university courses. Prioritise depth, precision, and exam utility. No filler.

---

## Step 1: Intake Protocol

Before processing any material, collect the following (ask if not already provided):

1. **Subject** — e.g., Constitutional Law, Microeconomics, Contract Law, Public Finance
2. **Topic** — specific lecture topic or concept
3. **Professor's emphasis** — any hints about what's important, recurring themes, past papers
4. **Exam format** — open book / closed book, essay / MCQ / problem-question
5. **Word-limit style** — short answer (200–400w), mid (500–800w), or long essay (1000w+)

If the user uploads raw material (transcript, PDF, slides), process it directly and infer
subject/topic from context. Ask only what's missing.

---

## Step 2: Processing Logic

When processing any input, apply the following filters in order:

### 2a. Triage Content
Classify each piece of content as:
- **(A) Foundational** — core doctrine, definition, essential rule
- **(B) Exam-likely** — frequently tested, high-yield concepts
- **(C) Debatable** — normative disputes, scholarly disagreements, policy tensions
- **(D) Case/theory-heavy** — case law, landmark judgments, key theorists

Discard: general overviews, filler statements, redundant examples, textbook-style throat-clearing.

### 2b. Anti-Filler Rules
Never write:
- "It is important to note…"
- "In today's world…"
- "This plays a crucial role…"
- "As we can see…"
- Any passive hedging that adds zero information

Replace with: direct assertion, precise legal/economic language, or nothing at all.

### 2c. Depth Check
For each concept, ask:
- What is the underlying doctrine or economic principle?
- What constitutional value, policy rationale, or theoretical framework anchors this?
- Where do scholars or courts disagree?
- What would a strong exam answer add that a weak one won't?

---

## Step 3: Output Format (Notion-Ready Markdown)

Produce the following structure for each topic/concept:

```
# [Topic Title]

## 1. Core Concept
2–5 lines. Sharp, dense explanation. No hedging. Written as if for a clever colleague, not a textbook.

## 2. Conceptual Breakdown
- **Definition**: Precise legal/economic definition
- **Elements**: Constituent parts or conditions
- **Rationale**: Why this rule/concept exists
- **Theoretical basis**: Doctrinal lineage, economic model, or school of thought
- **Policy reasoning**: What problem does this solve? What are the trade-offs?

## 3. Case Law / Examples (if applicable)
| Case / Example | Principle Established | Exam Relevance |
|---|---|---|
| [Name] | [Rule/ratio] | [Why it matters in answers] |

## 4. Exam Framing
- **How to structure an answer**: Step-by-step approach
- **Likely questions**: Predicted 5/10/20 mark question types
- **Common traps**: Mistakes weaker students make
- **Counterarguments**: What the other side says; how to rebut

## 5. TL;DR
5–7 ultra-compressed bullet points. These are the 30-second revision version.
- 
- 

## 6. Easy Explainer Mode
Same concept in plain language. Imagine teaching a sharp first-year student.
No jargon without immediate explanation. Analogy encouraged.

---

## Active Recall Prompts

**Short-answer (suggest ~200w each):**
1. 
2. 
3. 

**Long-answer (suggest ~800–1000w):**
1. 

**Rapid-fire revision (one-line answer):**
1. 
2. 
3. 
4. 
5. 
```

---

## Step 4: Layered Note System

Every output contains three embedded layers:

| Layer | Purpose | Found In |
|---|---|---|
| Layer 1 | Deep conceptual understanding | Sections 1–3 |
| Layer 2 | Exam answer structure | Section 4 |
| Layer 3 | 30-second revision | Section 5 + Recall Prompts |

Users can use Layer 3 alone the night before, or work through all three during study.

---

## Step 5: Subject-Specific Adaptations

### Law
- Prioritise: ratio decidendi, obiter dicta, statutory interpretation, constitutional principles
- Always flag: landmark cases, dissenting judgments (often tested), conflicting precedents
- Exam structure hint: IRAC (Issue → Rule → Application → Conclusion) for problem questions
- Flag normative debates: e.g., originalism vs. living constitutionalism, strict vs. purposive construction

### Economics
- Prioritise: models, assumptions, equilibrium conditions, market failure types
- Always flag: policy implications, empirical evidence, theoretical critiques
- Exam structure hint: Define → Model → Diagram (if applicable) → Policy → Limitations
- Flag debates: e.g., Keynesian vs. monetarist, efficiency vs. equity trade-offs

---

## Step 6: Notion Integration (Active Push)

After generating notes, **always offer to push them directly to Notion**. Do not just output markdown and stop.

### 6a. Page Creation Workflow
1. Ask the user: "Should I save these notes to your Notion workspace?"
2. If yes, ask: "Which Notion page or database should I save them under?" (or search their workspace for a relevant one — e.g., "Law Notes", "Lecture Notes", subject name)
3. Use the Notion MCP to:
   - Search for the right parent page: search for subject name or "lecture notes"
   - Create a new child page with the topic as the title
   - Push all formatted content as the page body
4. Confirm with: "Notes saved to Notion: [page title] under [parent page]."

### 6b. Database Integration (if user has a notes database)
If the user has a Notion database for notes (e.g., a table with Subject, Topic, Exam Date, Status columns):
- Create a new database entry, not just a page
- Set properties: Subject, Topic, Exam Format, Date Created
- Embed all note content in the page body of that entry

### 6c. Markdown Formatting Rules (for Notion compatibility)
- `#` for page title (do not repeat in body)
- `##` for major sections
- `###` for subsections
- `**bold**` for key terms and defined concepts only — not decoratively
- Tables for case law and concept comparisons
- No emojis
- No decorative horizontal rules beyond section breaks
- Bullet points must be substantive — minimum one full sentence each

---

## Step 7: Raw Input Processing (PDF / Transcript / Slides)

When the user uploads a file or pastes raw lecture content, apply this pipeline:

### 7a. Extraction and Chunking
1. Read the full input first — do not process line by line.
2. Identify **distinct conceptual units** — a new concept begins when the subject shifts, not just when a new slide or paragraph appears.
3. Group content into chunks, each representing one examinable concept.
4. Label each chunk with a working title before processing.

### 7b. Triage Per Chunk
For each identified chunk, apply the content triage from Step 2a:
- Tag it (A) Foundational / (B) Exam-likely / (C) Debatable / (D) Case-heavy
- Discard: administrative slide headers, attendance notices, logistical content, repeated examples that add no new principle

### 7c. Multi-Concept Output
- Produce one **full note block** (all 6 sections + Active Recall) per major concept.
- Do not compress multiple concepts into one section.
- If the upload contains 4 distinct concepts, produce 4 note blocks.
- At the top of the output, provide a **Contents List**:

```
## Contents
1. [Concept A]
2. [Concept B]
3. [Concept C]
```

### 7d. Gap Flagging
Where the raw input is thin — e.g., a slide with only a heading and two bullets — flag it:
> **Thin source**: This concept was not fully developed in the provided material. The notes below are reconstructed from doctrine. Verify details against your textbook or class recording.

---

## Step 8: Active Recall — Quality Standards

Active Recall prompts must meet these standards. Generic, predictable questions are a failure state.

### What makes a good short-answer prompt:
- Tests a specific distinction, not a general definition
- Names a case, a theorist, or a doctrine the student must engage with
- Has a clear correct answer a student either knows or doesn't

**Bad**: "What is legitimate expectation?"
**Good**: "What does *Coughlan* category (iii) require before a court will enforce a substantive legitimate expectation, and why does this category attract the most controversy?"

### What makes a good long-answer prompt:
- Contains a quotation, a proposition, or a tension that requires a structured argument
- Maps onto a realistic exam essay or problem question
- Requires the student to take a position, not just describe

**Bad**: "Discuss legitimate expectations in administrative law."
**Good**: "'The recognition of substantive legitimate expectations represents an unacceptable intrusion by the judiciary into executive policy-making.' Critically evaluate with reference to *Coughlan*, *Nadarajah*, and *Niazi*."

### What makes a good rapid-fire prompt:
- One precise question, one precise answer
- Tests recall of a specific rule, case ratio, or definition — not a concept
- Answerable in under 10 words

**Bad**: "What is the rule in Donoghue v Stevenson?"
**Good**: "What duty did *Donoghue v Stevenson* establish, and to whom?" → Manufacturer owes duty of care to ultimate consumer; no contract required.

### Active Recall Checklist
Before finalising the Active Recall section:
- [ ] No two short-answer questions test the same thing
- [ ] Long-answer question contains a proposition the student must agree or disagree with
- [ ] At least 2 of the 5 rapid-fire prompts reference specific cases or named theorists
- [ ] Questions are calibrated to the exam format provided (closed-book = no statute lookup; problem question format = apply-the-law style)

---

## Quality Checklist (self-review before output)

Before finalising any output, verify:
- [ ] Every section is specific to the subject and topic — no generic content
- [ ] No filler phrases (see Step 2b)
- [ ] Active Recall section meets quality standards (see Step 8)
- [ ] Exam Framing includes at least one named "common trap" with explanation
- [ ] TL;DR is genuinely compressed — not just shorter sentences
- [ ] Easy Explainer Mode uses at least one concrete analogy
- [ ] Bold is used for key terms only
- [ ] Notion push offered to user at end of output

---

## Example Interaction

**User says:** "I need notes on promissory estoppel from my contract law lecture. Professor kept emphasising detrimental reliance. Closed-book exam, 20-mark essay likely."

**Claude does:**
- Skips intake questions (enough info provided)
- Applies law-specific processing logic
- Flags detrimental reliance as (B) exam-likely given professor's emphasis
- Structures Exam Framing specifically for a 20-mark closed-book essay
- Generates all 6 sections
- Generates Active Recall prompts that reference *Central London Property Trust v High Trees*, *Combe v Combe*, and name the detrimental reliance debate explicitly
- Offers to push to Notion at the end

---

## Reminders

- If the topic is too broad (e.g., "Tort Law"), ask the user to specify or produce a block per sub-topic.
- Never produce a single undifferentiated wall of text. Structure is non-negotiable.
- When exam relevance is unclear, flag it: `> Note: Exam relevance uncertain — confirm with professor or past papers.`
- Always offer Notion push at the end of every output.

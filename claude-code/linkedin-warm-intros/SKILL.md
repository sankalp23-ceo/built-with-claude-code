---
name: linkedin-warm-intros
description: "Map paths into a target company from the user's LinkedIn connections export. Use whenever the user asks 'who do I know at [company]', 'find warm intros to [firm]', 'who can introduce me at [organisation]', or names a firm they're applying to or wants to network into. Returns three lists — direct 1st-degree contacts at the company, ecosystem brokers (competitor-firm contacts likely to know someone there), and affinity asks (warm contacts who can be asked who they know) — and drafts a per-contact outreach message in the user's voice based on the strongest shared-history signal. Re-runnable for any company by passing the company name."
---

# LinkedIn Warm-Intros Skill

This skill turns the user's LinkedIn Connections.csv export into a usable warm-intro map for any target company. It is data-grounded: it only claims what's in the export, and is honest about the export's limit (no 2nd-degree edges visible).

## Inputs

A target company name, free-form. Examples: Trilegal, Cyril Amarchand Mangaldas, Nishith Desai Associates, Linklaters. Fuzzy matching is built in — token-subset and similarity ratio — so CAM, Cyril Amarchand, and Cyril Amarchand Mangaldas and Co all collapse to the same firm.

If the user gives an industry instead of a company ("any AI firm", "magic-circle firms"), ask for the specific name. Don't guess.

## Run sequence

1. **Run the script.** From the skill directory:
   ```bash
   python3 ~/.claude/skills/linkedin-warm-intros/find_contacts.py "TargetCompany"
   ```
   Add `--json` if you need structured output for further filtering.

2. **Read the three sections.** The script returns:
   - **Direct contacts** — fuzzy company match against Connections.csv.
   - **Ecosystem brokers** — contacts at the target's competitor firms (tier-1 Indian firms, calibrated to the user's network). They can plausibly know someone currently at the target.
   - **Affinity asks** — contacts warm to the user (same school / society / shared prior firm) but without target proximity. They can be asked "do you know anyone at X?" rather than asked for a direct intro.

3. **Draft messages.** For each contact the user wants to reach out to, pick the strongest signal from the Signals line and apply the matching template (below). Never send the same template to two contacts — always personalise on title, recent post, or specific overlap.

4. **Output format.** Default to a table per section followed by drafted DM/email bodies for the top 3–5 contacts the user is most likely to message. Don't draft messages for everyone unless asked — it's noise. Ask which contacts to draft for if there are more than five strong candidates.

## What the data does and does not contain

| Available | Not available |
| --- | --- |
| Connection's current company + position | Their school (unless in their title) |
| URL to their profile | Their other connections (no 2nd-degree edges) |
| Date the user connected with them | Their email (unless they opted in) |
| The user's own positions, education, profile | Past employers of the connection |

This shapes one important limit: **true 2nd-degree paths cannot be enumerated** from the export. "Ecosystem brokers" are heuristic proxies — people likely to have a relevant contact, not confirmed bridges. Be honest about this in any output. Don't write "Person A is connected to Person B at Target" unless that's been verified outside the export.

## Signal taxonomy

The script tags each contact with zero or more of these signals. They drive template selection.

| Signal | Meaning |
| --- | --- |
| `prior-firm:NAME` | Currently or recently at a firm the user also worked at (the `PRIOR_FIRMS` list in `find_contacts.py`) |
| `school` | At the user's school (`SCHOOL_KEYWORDS`) — student, alum, faculty, or staff |
| `practice:KEYWORD` | Practice keyword in their title — arbitration, mediation, adr, dispute resolution, disputes, litigation |
| `legaltech` | Mentions AI, GenAI, legaltech, ML in their title — strong fit for the user's legal-tech side |
| `city` | Based in the user's city (`CITY_KEYWORDS`) |
| `tier1-adjacent` | At a tier-1 Indian firm that is not the target — best ecosystem broker signal |
| `mentions-target` | Mentions the target by name in their position field (often signals a former employee) |

## Template library

Pick the template by **strongest** signal, in this priority order: mentions-target, prior-firm, school, practice, legaltech, tier1-adjacent, city, (none).

Keep messages tight. The voice is direct, specific, and refuses generic openers. No "I hope this finds you well." No "I came across your profile." Always one concrete reason this person, then one concrete ask.

Placeholders in the templates use curly braces — replace them with real values before sending.

### A. Direct contact at the target (1st-degree)

Use whenever the contact already works at the target — these are the most valuable. Vary by their seniority (intern vs partner) and by any signal present.

**A1. Direct + intern/junior, no other signal**
> Hi {first_name} — saw you're interning at {target} ({team_or_practice_if_known}). I'm applying for the {role/period} cohort there and would really value 10 minutes on what the application process actually looks like and what they look for in an intern. Open to a quick call this week or next?

**A2. Direct + senior (associate / partner / head)**
> Hi {first_name} — I'm a {year} student at {school}, with internships at {1–2 most relevant prior firms} and a current focus on {arbitration / dispute resolution / legal technology}. I'm applying to {target}'s {specific team if known} and would really appreciate a brief conversation about the practice and what {target} weighs at the application stage. Happy to send across my CV in advance if that's useful.

**A3. Direct + legaltech signal**
> Hi {first_name} — I've been following {target}'s legal-tech work and your role on it. Outside of disputes I build at the intersection of law and AI — currently {your legal-tech project}. I'd love 15 minutes to hear how legal-tech is actually being deployed at {target} and where the rough edges are. Any chance you'd be open to it?

**A4. Direct + practice signal (arbitration, mediation, adr, disputes)**
> Hi {first_name} — saw you're at {target} on the {practice} side. I'm a {year} student at {school} working in the same area — internships at {1–2 prior firms in disputes}, and {relevant competitions or societies}. I'm applying for {target}'s {team} and would really value a short conversation on what they look for and what the practice actually feels like day-to-day.

### B. Ecosystem broker — contact at a competitor firm

These are not at the target, but plausibly know someone who is. The ask is for an introduction, not for information about the target.

**B1. Tier-1 adjacent, generic**
> Hi {first_name} — quick ask. I'm applying to {target} for the {period} cohort and trying to do this with as much signal as possible rather than just dropping a CV in. You're at {their_firm}, which sits in the same orbit — by any chance do you know anyone at {target} who'd be open to a short conversation about the application process? Totally fine if not, just thought it was worth asking.

**B2. Tier-1 adjacent + shared practice**
> Hi {first_name} — I noticed you're at {their_firm} on the {practice} side. I'm a {year} student at {school} working in the same area and applying to {target}'s {team} this cycle. If you know anyone there in {practice} who'd be open to a quick call, an intro would mean a lot. If not, no worries at all.

### C. Affinity ask — warm to me, not target-proximate

**C1. Same school or society**
> Hey {first_name} — hope your {term/cycle} is going well. I'm applying to {target} for the {period} cohort. Long shot, but on the off chance you know anyone there who'd be open to a quick chat about the practice or process, I'd really appreciate the intro. Either way, would be good to catch up properly soon.

**C2. Shared prior firm**
> Hey {first_name} — hope all's well since {shared_firm}. Quick one — I'm applying to {target} and wondered if you know anyone there from your end of the network. No pressure if not; happy to send across my CV either way if you want a look before I send it in.

**C3. Same practice area, no school/firm tie**
> Hi {first_name} — I work in {practice} too ({year} student at {school}, currently interning around {recent firm}). I'm applying to {target}'s {team} this cycle. If you happen to know anyone there in {practice}, an intro would really help. If not, no problem — thanks anyway.

## Voice rules — apply to every template before sending

These are non-negotiable. The point of the skill is that messages sound like the user wrote them, not Claude.

- **No AI-isms.** No "I hope this message finds you well", no "I came across your profile", no "I'd love to learn more about your journey", no em-dash overuse, no rule-of-three sentences, no "passion / passionate". The de-ai-writing and humanizer skills can be invoked on the draft if needed.
- **One concrete reason this person.** A specific signal — same firm, same school, same practice area, a piece of their actual work. If no concrete reason exists, the contact probably belongs in the broker list, not the direct-message list.
- **One concrete ask.** A 15-minute call, an intro, a question. Never "would love to connect" with no follow-up.
- **No CV in first message** unless they're a direct senior contact (template A2) and the offer is "happy to send if useful." Don't attach pre-emptively.
- **Length: 4–6 sentences.** If a template runs longer once filled in, cut.
- **Sign off with first name only.** No formal "Regards / Best regards" — just "— {first name}".
- **If outreach is by InMail or LinkedIn DM**, drop the greeting line entirely and start with the concrete reason.

## Handling edge cases

- **Zero direct contacts at target.** Lead with ecosystem brokers. Tell the user clearly that no direct contact exists and that the best move is asking 2–3 ecosystem brokers in parallel.
- **Several direct contacts at the same junior level (e.g., 15 interns at one firm).** Don't draft 15 messages. Pick the 3 most recent connections plus any with a relevant signal (legaltech, practice). Those are most likely to respond and most useful. Ask the user to confirm before drafting more.
- **Direct contact is a senior partner with no signal overlap.** Use template A2 but be explicit: cold-asks to partners convert poorly. Suggest going through a junior intern first if one exists.
- **User asks for "2nd-degree paths".** Be honest: the LinkedIn export doesn't expose 2nd-degree edges. What we can do is identify which 1st-degree connections are best positioned to introduce — that's the ecosystem-brokers list. Don't fabricate paths.
- **Target name is ambiguous.** If fuzzy matching returns matches with confidence below 1.0, surface them and ask the user to confirm the intended firm.
- **The export is stale.** Connections added after the export date won't appear. If the user expects someone specific and they're missing, mention this.

## Pairing with other skills

- **a personal voice skill**, if you have one — invoke after drafting messages to tighten prose.
- **humanizer / de-ai-writing** — invoke if any drafted message reads like an AI wrote it.
- **a CV skill**, if you have one — if the user is preparing a CV alongside outreach, pair the two.

## Re-running for a new company

The skill is parameterised on company name. To rerun:

```bash
python3 ~/.claude/skills/linkedin-warm-intros/find_contacts.py "New Target Co"
```

The connections.csv in the skill directory is the canonical data source. To refresh from a new LinkedIn export:

```bash
unzip -o /path/to/new/Basic_LinkedInDataExport_DATE.zip Connections.csv \
  -d ~/.claude/skills/linkedin-warm-intros/
```

(LinkedIn's export filename and preamble may change — the script handles a 3-line note preamble by scanning for the "First Name," header row.)

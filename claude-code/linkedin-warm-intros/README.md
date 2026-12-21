# linkedin-warm-intros

A Claude Code skill that answers "who do I know at [firm]?" from your own LinkedIn data
export, then drafts the messages.

`find_contacts.py` reads `Connections.csv` and returns three lists for any target:

1. **Direct contacts** at the firm (fuzzy matching, so "CAM", "Cyril Amarchand" and "Cyril
   Amarchand Mangaldas and Co" are the same firm).
2. **Ecosystem brokers**: contacts at peer firms who plausibly know someone there.
3. **Affinity asks**: people warm to you (same school, same prior firm, same practice area)
   who can be asked "do you know anyone at X?".

Each contact is tagged with signals (`prior-firm`, `school`, `practice:arbitration`,
`legaltech`, `mentions-target`, ...) and `SKILL.md` picks a message template by the strongest
signal, with voice rules that keep the drafts short and specific.

The export has no second-degree connections, so the skill says so instead of inventing
introduction paths.

## Use

```bash
mkdir -p ~/.claude/skills/linkedin-warm-intros && cp SKILL.md find_contacts.py ~/.claude/skills/linkedin-warm-intros/
unzip -o Basic_LinkedInDataExport_*.zip Connections.csv -d ~/.claude/skills/linkedin-warm-intros/
python3 ~/.claude/skills/linkedin-warm-intros/find_contacts.py "Trilegal"
```

Edit `PRIOR_FIRMS`, `SCHOOL_KEYWORDS`, `CITY_KEYWORDS` and the other keyword lists in `find_contacts.py` to your own history. No
connections data is included in this repository.

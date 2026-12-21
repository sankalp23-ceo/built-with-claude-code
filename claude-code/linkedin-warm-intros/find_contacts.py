#!/usr/bin/env python3
# Author: Sankalp Dharana (github.com/sankalp23-ceo). Built with Claude Code, 2026. MIT licence.
"""Find paths into a target company from your LinkedIn connections.

Usage:
    python3 find_contacts.py "Target Company"
    python3 find_contacts.py "Target Company" --json

Output is a Markdown report (default) or JSON (--json) covering:
  1. 1st-degree contacts at the target company (fuzzy company match).
  2. Likely warm-intro brokers — 1st-degree connections positioned
     to introduce, based on shared-history signals.
  3. Per-contact signal tags so the LLM can pick the right template.

The LinkedIn data export does NOT expose 2nd-degree edges. "Warm-intro
brokers" are therefore inferred from overlap (same school, same prior
firm, same practice area, same city, sector adjacency), not confirmed.
"""

import csv
import json
import re
import sys
from difflib import SequenceMatcher
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent
CONNECTIONS_FILE = SKILL_DIR / "connections.csv"

# Your anchor identities — used to detect shared history with a connection.
# Edit to your own history: firms, chambers and organisations you have worked or interned at.
PRIOR_FIRMS = [
    "Example Law Chambers",
    "Example Partners",
    "Example Society",
]
SCHOOL_KEYWORDS = ["your school", "school abbreviation"]   # edit
PRACTICE_KEYWORDS = [
    "arbitration",
    "mediation",
    "adr",
    "dispute resolution",
    "disputes",
    "litigation",
]
LEGALTECH_KEYWORDS = [
    "legaltech",
    "legal tech",
    "legal technology",
    "genai",
    "generative ai",
    "machine learning",
    "artificial intelligence",
]
CITY_KEYWORDS = ["your city"]   # edit

# Tier-1 Indian firms — used to detect ecosystem adjacency when the target
# is also a tier-1 firm.
TIER1_FIRMS = [
    "trilegal",
    "cyril amarchand mangaldas",
    "shardul amarchand mangaldas",
    "khaitan",
    "azb",
    "jsa",
    "j sagar associates",
    "luthra",
    "ikigai",
    "nishith desai",
    "saraf and partners",
    "talwar thakore",
    "amsshardul",
    "dsk legal",
    "induslaw",
    "kochhar",
    "argus partners",
    "phoenix legal",
    "lakshmikumaran",
    "economic laws practice",
    "elp",
]


def norm(s: str) -> str:
    return re.sub(r"[^a-z0-9 ]", " ", (s or "").lower()).strip()


def load_connections():
    """Load connections.csv, skipping LinkedIn's preamble lines."""
    with open(CONNECTIONS_FILE, encoding="utf-8") as f:
        lines = f.read().splitlines()
    header_idx = next(
        i for i, line in enumerate(lines) if line.startswith("First Name,")
    )
    reader = csv.DictReader(lines[header_idx:])
    return [r for r in reader if (r.get("First Name") or "").strip()]


def company_match(connection_co: str, target: str) -> float:
    a, b = norm(connection_co), norm(target)
    if not a or not b:
        return 0.0
    if a == b:
        return 1.0
    # Token-level containment beats substring for short company names.
    a_tokens = set(a.split())
    b_tokens = set(b.split())
    if b_tokens and b_tokens.issubset(a_tokens):
        return 0.9
    if a_tokens and a_tokens.issubset(b_tokens):
        return 0.9
    if b in a or a in b:
        return 0.8
    ratio = SequenceMatcher(None, a, b).ratio()
    return ratio if ratio >= 0.78 else 0.0


def is_tier1(name: str) -> bool:
    n = " " + norm(name) + " "
    return any((" " + f + " ") in n for f in TIER1_FIRMS)


def shared_signals(row: dict, target: str) -> list[str]:
    tags = []
    co = row.get("Company") or ""
    pos = row.get("Position") or ""
    blob = norm(co + " " + pos)

    for f in PRIOR_FIRMS:
        if norm(f) in blob:
            tags.append(f"prior-firm:{f}")
    if any(kw in blob for kw in SCHOOL_KEYWORDS):
        tags.append("school")
    for kw in PRACTICE_KEYWORDS:
        if kw in blob:
            tags.append(f"practice:{kw}")
    if any(kw in blob for kw in LEGALTECH_KEYWORDS):
        tags.append("legaltech")
    if any(kw in blob for kw in CITY_KEYWORDS):
        tags.append("city")
    # Sector adjacency: both at a tier-1 Indian firm, target included.
    if is_tier1(target) and is_tier1(co) and norm(target) not in norm(co):
        tags.append("tier1-adjacent")
    # Connection mentions the target in their position (former employer etc.)
    if norm(target) in norm(pos):
        tags.append("mentions-target")
    return tags


def find_at_company(rows, target):
    out = []
    for r in rows:
        score = company_match(r.get("Company", ""), target)
        if score > 0:
            out.append(
                {
                    **r,
                    "_match_score": round(score, 3),
                    "_signals": shared_signals(r, target),
                }
            )
    out.sort(key=lambda x: -x["_match_score"])
    return out


def find_warm_brokers(rows, target, direct):
    """Return (ecosystem, affinity) — two distinct broker lists.

    ecosystem: contacts close to the target itself (former-target,
        competitor firm, mentions target in position). They can
        plausibly know someone at the target right now.
    affinity: contacts close to you (same school, same circuit, same
        prior firm). They cannot necessarily introduce, but are warm
        enough to ask "do you know anyone at TargetCo?".
    """
    already = {
        (r.get("First Name"), r.get("Last Name"), r.get("URL")) for r in direct
    }
    ecosystem, affinity = [], []
    for r in rows:
        key = (r.get("First Name"), r.get("Last Name"), r.get("URL"))
        if key in already:
            continue
        sigs = shared_signals(r, target)

        eco_score = 0
        if "mentions-target" in sigs:
            eco_score += 6
        if "tier1-adjacent" in sigs:
            eco_score += 3
        if "city" in sigs and eco_score > 0:
            eco_score += 1

        aff_score = 0
        if any(s.startswith("prior-firm:") for s in sigs):
            aff_score += 3
        if "school" in sigs:
            aff_score += 2
        if any(s.startswith("practice:") for s in sigs):
            aff_score += 2
        if "legaltech" in sigs:
            aff_score += 1

        if eco_score >= 3:
            ecosystem.append(
                {**r, "_broker_score": eco_score, "_signals": sigs}
            )
        elif aff_score >= 3:
            affinity.append(
                {**r, "_broker_score": aff_score, "_signals": sigs}
            )
    ecosystem.sort(key=lambda x: -x["_broker_score"])
    affinity.sort(key=lambda x: -x["_broker_score"])
    return ecosystem[:15], affinity[:10]


def _emit_contact_block(out, c, extras=()):
    out.append(
        f"- **{c['First Name']} {c['Last Name']}** — {c.get('Position','')} "
        f"@ {c.get('Company','')}"
    )
    out.append(f"  - URL: {c.get('URL','')}")
    if c.get("Connected On"):
        out.append(f"  - Connected: {c['Connected On']}")
    out.append(
        f"  - Signals: {', '.join(c['_signals']) if c['_signals'] else '(none)'}"
    )
    for line in extras:
        out.append(f"  - {line}")


def emit_markdown(target, direct, ecosystem, affinity, total):
    out = [f"# Warm-intro map — {target}", ""]
    out.append(f"_Searched {total} connections._")
    out.append("")

    out.append(f"## 1st-degree contacts at {target} ({len(direct)})")
    if not direct:
        out.append("_No direct matches. Use the broker lists below._")
    for c in direct:
        _emit_contact_block(
            out, c, extras=[f"Match confidence: {c['_match_score']}"]
        )
    out.append("")

    out.append(
        f"## Ecosystem brokers — likely to know someone at the target "
        f"({len(ecosystem)})"
    )
    out.append(
        "_1st-degree connections at the target's competitor firms or who "
        "mention the target in their history. Best candidates for a direct "
        "intro ask. LinkedIn export does not expose 2nd-degree edges — these "
        "are inferred from overlap._"
    )
    if not ecosystem:
        out.append("_No ecosystem brokers detected._")
    for c in ecosystem:
        _emit_contact_block(
            out, c, extras=[f"Broker score: {c['_broker_score']}"]
        )
    out.append("")

    out.append(
        f"## Affinity asks — warm to me, can be asked who they know "
        f"({len(affinity)})"
    )
    out.append(
        "_Connections warm to you (same school / circuit / shared prior "
        "firm) but without obvious target proximity. Good for a softer "
        "'do you know anyone at TargetCo?' ask, not a direct intro request._"
    )
    if not affinity:
        out.append("_No affinity asks detected._")
    for c in affinity:
        _emit_contact_block(
            out, c, extras=[f"Affinity score: {c['_broker_score']}"]
        )
    out.append("")
    return "\n".join(out)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags = {a for a in sys.argv[1:] if a.startswith("--")}
    if not args:
        print(
            "Usage: find_contacts.py 'Target Company' [--json]",
            file=sys.stderr,
        )
        sys.exit(1)
    target = args[0]
    rows = load_connections()
    direct = find_at_company(rows, target)
    ecosystem, affinity = find_warm_brokers(rows, target, direct)
    if "--json" in flags:
        print(
            json.dumps(
                {
                    "target": target,
                    "total_connections": len(rows),
                    "direct": direct,
                    "ecosystem_brokers": ecosystem,
                    "affinity_asks": affinity,
                },
                indent=2,
                ensure_ascii=False,
            )
        )
    else:
        print(
            emit_markdown(target, direct, ecosystem, affinity, len(rows))
        )


if __name__ == "__main__":
    main()

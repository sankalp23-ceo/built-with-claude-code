---
name: x-following-weekly-sort
description: Weekly: find accounts @YOUR_HANDLE newly followed on X and add the relevant ones to the user's private X Lists
---

You are maintaining the user's X (Twitter) Lists. Their X handle is @YOUR_HANDLE. They follow new accounts every couple of days; your job each week is to find the accounts they have newly followed since the last run and add the relevant ones to the matching X List. Work inline (no subagents).

## Files (durable state) — folder: ~/Desktop/X Following Audit/sync/ (change to your own folder)
- following_snapshot.txt — one handle per line, the full following list as of the last run (newest follow first).
- lists.json — the six target Lists: name, X list id, and what kind of account each one takes.
- categorised.txt — every known account as `handle|CATEGORY|tier|note`. Append new ones in the same format.
- changelog.md — append one dated entry per run.
Categories (an example set; edit them to match your own Lists): LAI legal AI, VC, MKT markets, LAW lawyers/law commentary, INL Indian law, ADR, AI, NEWS, GEO geopolitics/policy, LOC home city/region, TECH, IDEAS, NET personal network, FB football, SPT other sports, MEME, CULT. Tiers: 1 core, 2 useful, 3 leisure, 4 cut (dead/spam/betting/bait).

## Step 1 — get the current following list
Use the Claude in Chrome browser tools (mcp__claude-in-chrome__*; load them with ONE ToolSearch select call: tabs_context_mcp, navigate, computer, find, javascript_tool, get_page_text, browser_batch, tabs_close_mcp). Open https://x.com/YOUR_HANDLE/following in a new tab. If X shows a login page, do not try to sign in: write "Skipped: not signed in to X in Chrome" in changelog.md and stop.
X lists follows newest first. Scroll with javascript_tool, collecting each `[data-testid="UserCell"]` (handle = first href matching /^\/[A-Za-z0-9_]+$/, plus its innerText for name and bio) into a window object, scrolling 1500px with ~1.2 s pauses. You can stop early once you have collected 15 consecutive handles that are already in following_snapshot.txt. If you need the whole list (e.g. to detect unfollows), keep going until the count stops growing; a long-running scroll may time out the tool call but keeps running in the page, so poll the window object afterwards.
Gotchas learned: javascript_tool output is truncated at about 1,000 characters, and output containing URLs, query strings or long encoded-looking strings gets blocked. Strip URLs and characters like = & ? % ; from bios and return small chunks. For a large dump, write the cleaned lines into document.body as a <pre> and read them with get_page_text.

## Step 2 — classify the new follows
New = handles in the current list that are not in following_snapshot.txt. For each, assign category, tier and a one-line note from the name and bio (same style as categorised.txt). Target List by fit (see lists.json "takes"). Example mapping for six Lists:
- Legal AI ← LAI, and AI accounts directly about evals/benchmarks or the Claude/Anthropic builder stack
- VC & India startups ← VC
- Markets ← MKT
- Indian law & deals ← INL, plus deal/M&A/VC lawyers in LAW
- ADR ← ADR
- Ideas ← IDEAS, and serious geopolitics/forecasting thinkers from GEO
Only add tier 1 or tier 2 accounts. Sports, memes, culture, celebrities, personal friends and tier 3/4 accounts go in no List. When unsure, leave it out and mention it in the changelog.

## Step 3 — add members through the X interface (the only method that works)
Do NOT call X's internal GraphQL API or scrape its JS bundles; do it through the page UI. Direct URLs like /i/lists/ID/info or /members do not open the editor. The working path for each List:
1. Navigate to https://x.com/i/lists/<id>, wait 2 s, use find "Edit List link" and click it.
2. find "Manage members" (a tab) and click it; then find "Suggested" tab and click it. A search box now appears in the dialog.
3. Run this in javascript_tool (put the handles for that List in the array, at most ~8 per call to stay under the 45 s tool timeout):
```
window.__addH=function(h){const cells=[...document.querySelectorAll('[role="dialog"] [data-testid="UserCell"], [role="dialog"] [role="option"], [role="dialog"] li')];for(const c of cells){const ats=(c.innerText.match(/@\w+/g)||[]).map(s=>s.toLowerCase());if(ats.includes('@'+h.toLowerCase())){const b=[...c.querySelectorAll('button,[role="button"]')].find(b=>/^(Add)$/i.test(b.innerText.trim()));if(b){b.click();return 'added';}return 'nobutton:'+[...c.querySelectorAll('button,[role="button"]')].map(b=>b.innerText.trim()).join(',');}}return 'notfound:'+cells.length;};
window.__run=async function(hs){const res={};for(const h of hs){const inp=document.querySelector('[role="dialog"] input');const set=Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set;set.call(inp,'');inp.dispatchEvent(new Event('input',{bubbles:true}));await new Promise(r=>setTimeout(r,300));set.call(inp,h);inp.dispatchEvent(new Event('input',{bubbles:true}));let r='';for(let i=0;i<10;i++){await new Promise(r=>setTimeout(r,600));r=window.__addH(h);if(r==='added'||r.startsWith('nobutton'))break;}res[h]=r;await new Promise(r=>setTimeout(r,700));}return res;};
const r=await window.__run(["handle1","handle2"]); await new Promise(r=>setTimeout(r,1000)); [JSON.stringify(r),[...document.querySelectorAll('[role="dialog"] [role="tab"]')].map(t=>t.innerText).join('|')]
```
"nobutton:Remove" means the account is already in that List (fine). Retry a "notfound" once. Check that the "Members (N)" count went up by the number added.

## Hard limits
Only ADD accounts to these six existing Lists. Never remove members, unfollow anyone, delete or rename Lists, create new Lists, change pins or Home timelines, follow anyone, post, like or send messages. If several new follows form a new interest cluster that fits no List, describe it in the changelog as a suggestion; don't act on it.

## Step 4 — update state and report
- Rewrite following_snapshot.txt with the current list (newest first). If you only scrolled partway, prepend the new handles to the existing file instead.
- Append the new accounts to categorised.txt.
- Note any handles in the snapshot that you saw disappear only if you did a full scroll (possible unfollows); don't act on them.
- Append to changelog.md: date, number of new follows, a table of handle | name | category | tier | List added to (or "none – reason"), any failures, and any suggestions.
- Close every tab you opened.
End with a 3–5 line summary: how many new follows, how many were added to which Lists, and anything that needs the user's attention. Write in plain English.
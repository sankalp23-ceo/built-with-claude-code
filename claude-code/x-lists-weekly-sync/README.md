# x-lists-weekly-sync

A Claude Code scheduled task that keeps a user's X (Twitter) Lists in order without them
touching anything. Every Sunday it:

1. opens the user's following page in Chrome (through Claude in Chrome) and collects the accounts
   followed since the last run;
2. classifies each new account into one of 17 categories and four tiers from its name and
   bio (legal AI, VC, markets, Indian law, ADR, ideas, ... down to sports and memes);
3. adds only tier 1 and tier 2 accounts to the matching private List, through X's own
   "Edit List" interface;
4. checks the member count went up, and appends a dated entry to a changelog.

State lives in plain files: a snapshot of the following list, the List definitions, every
account's category, and the changelog.

`SKILL.md` is the full prompt, including the hard-won details: which UI path actually opens
the List editor, how to scroll and collect cells, and how to get around tool output limits.
If X is not signed in, it stops and logs that instead of trying to sign in.

Set it up in the Claude desktop app as a scheduled task with this file as its prompt, and
replace `YOUR_HANDLE` and the state folder with your own.

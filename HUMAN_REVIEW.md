# Phase 7: Human Review

NetSage AI follows:

**AI recommends. Human approves.**

The reviewer can:

- ACCEPT
- EDIT
- REJECT

Each review stores the case ID, AI diagnosis, AI confidence, decision, optional corrected diagnosis, correction reason, and timestamp.

EDIT requires a human final diagnosis. REJECT requires a correction reason.

Reviews are stored locally in `data/human_reviews.json`. This simple persistence mechanism is intentional at this stage and can later be consumed by Phase 8 Responsible AI evaluation.

# Phase 6: Diagnosis Integration

The integration layer combines three distinct outputs without merging away their meaning:

1. **Rule Engine**: deterministic findings from supplied evidence.
2. **AI Diagnosis**: evidence-constrained interpretation.
3. **Security Insight**: conservative security and CIA impact interpretation.

The final result keeps all three layers visible. Deterministic findings are never silently replaced by AI reasoning, and the AI answer key restrictions remain in force.

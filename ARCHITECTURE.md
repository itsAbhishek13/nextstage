# NetSage AI Architecture

NetSage AI uses a layered decision-support architecture:

1. **Dataset layer** stores real troubleshooting cases.
2. **Evidence layer** parses supplied CLI output into normalized evidence.
3. **Rule layer** applies deterministic validation.
4. **AI layer** interprets only supplied evidence and rule findings.
5. **Security layer** identifies supported configuration risk and CIA impact.
6. **Integration layer** preserves each output source separately.
7. **Human review layer** accepts, edits or rejects AI recommendations.
8. **Responsible AI layer** evaluates human agreement and confidence behavior.
9. **UI layer** presents the workflow through Streamlit.

The separation prevents AI reasoning from silently replacing deterministic results.

Network Case → Evidence Analyzer → Rule-Based Engine → AI Diagnosis + Security Insight → Integrated Diagnosis → Human Review → Responsible AI Evaluation

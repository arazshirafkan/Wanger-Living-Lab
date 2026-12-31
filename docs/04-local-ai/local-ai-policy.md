# Local AI and automation policy
Status: PROPOSED

## Appropriate uses
Natural-language help for manuals; maintenance search; energy-use summaries; anomaly triage; reminders; optional conversational interface; draft reports.

## Not permitted as sole authority
Medical diagnosis or emergency triage; child supervision; legal guardianship; animal welfare decisions; fire/electrical protection; access decisions that could endanger residents; autonomous control of safety-critical equipment without independently validated safeguards.

## Local-first requirements
AI features are optional. Core controls work if AI is stopped, wrong or disconnected. Do not send household audio, video, occupancy or personal data to external services by default. Any external processing requires explicit informed approval and data minimization. Provide a visible indication when AI is active. Keep human override and explainable rule-based fallback.

## Evaluation criteria
Accuracy; latency; hardware cost and power; offline performance; privacy; update provenance; failure behavior; usability by non-technical caregivers.

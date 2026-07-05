# Agent Design Template

Before writing code for an autonomous agent, map out its architecture using this template. This prevents scope creep and ensures you handle failure modes gracefully.

## 1. Core Purpose
**What is the singular goal of this agent?**
[e.g., To extract specific clauses from legal contracts and format them into a risk report.]

## 2. Inputs & Triggers
**How is the agent invoked, and what data does it receive?**
- **Trigger:** [e.g., A new PDF is uploaded to an S3 bucket.]
- **Input Data Format:** [e.g., Raw text extracted via OCR.]

## 3. Outputs & Destinations
**What does the agent produce, and where does it go?**
- **Output Format:** [e.g., A JSON object containing the extracted clauses.]
- **Destination:** [e.g., Inserted into a Postgres database and emailed to the user.]

## 4. Tool Access
**What external systems can the agent interact with?**
*Limit these strictly. Only give the agent the tools it absolutely needs.*
1. [e.g., Calculator tool for basic math.]
2. [e.g., Search tool to query the internal knowledge base.]

## 5. Model Routing
**Which LLMs will handle which tasks?**
- **Routing Logic:** [e.g., Use Claude 3 Haiku for initial text extraction (cheap/fast), and GPT-4o for complex reasoning on the extracted text (expensive/accurate).]

## 6. Permissions & Boundaries
**What is the agent explicitly forbidden from doing?**
- [e.g., The agent cannot delete records from the database.]
- [e.g., The agent cannot send emails to external domains.]

## 7. Human-in-the-Loop (HITL) Points
**Where does a human need to approve the agent's work?**
- [e.g., A human must review the final risk report before it is sent to the client.]

## 8. Failure Modes & Fallbacks
**What happens when the agent fails?**
- **Scenario:** The LLM hallucinates or returns invalid JSON.
- **Fallback:** [e.g., Retry up to 3 times. If it still fails, escalate to a human operator via Slack.]

## 9. Logging & Observability
**How will you track the agent's performance?**
- [e.g., Log all prompts and responses to LangSmith or a custom database table for future fine-tuning.]

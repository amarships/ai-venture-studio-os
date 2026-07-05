# MVP Scope Template

When you transition from the Concierge MVP to the automated MVP, use this template to strictly limit the scope of your engineering efforts. 

Scope creep kills velocity.

## Core Objective

**What is the single action this MVP must accomplish?**
[e.g., Automatically ingest an email attachment, extract 5 specific data points using an LLM, and insert them into a database.]

## In Scope (Must Have)

List the absolute minimum features required to deliver the core objective. If a feature does not directly contribute to the core objective, it goes in the "Out of Scope" section.

1. [e.g., Webhook to receive incoming emails via SendGrid.]
2. [e.g., Python script to parse the email and send the text to the OpenAI API.]
3. [e.g., Basic prompt to extract the 5 data points in JSON format.]
4. [e.g., Script to write the JSON to a Postgres database.]

## Out of Scope (Will Not Build Yet)

Be ruthless here.

1. [e.g., A user-facing dashboard or frontend UI (we will just send them a daily email report for now).]
2. [e.g., User authentication and login systems.]
3. [e.g., Handling complex edge cases like corrupted PDFs.]
4. [e.g., Multi-model routing for cost optimization.]

## Technical Stack

Keep it boring and reliable.

- **Infrastructure:** [e.g., Vercel, Heroku, AWS]
- **Backend:** [e.g., Python/FastAPI, Node.js]
- **Database:** [e.g., Supabase, Firebase]
- **LLM Provider:** [e.g., OpenAI API, Anthropic API]

# Example: Outbound Sales Agent

This document outlines the architecture for an Outbound Sales Agent designed to research prospects and draft highly personalized outreach emails.

## Core Purpose
To increase outbound conversion rates by generating hyper-personalized email drafts based on a prospect's recent company news, LinkedIn activity, and specific pain points.

## Architecture

### 1. Trigger
- **Automated Invocation:** A new lead is added to the CRM (e.g., Salesforce, HubSpot) with their LinkedIn URL and company website.

### 2. Tools
The agent is equipped with the following tools:
- **LinkedIn Scraper API:** To extract the prospect's recent posts and professional background.
- **Company Website Scraper:** To extract the company's "About Us" and recent press releases.
- **CRM Integration:** To read lead data and update the lead record with the drafted email.

### 3. Workflow Steps
1. **Prospect Research:** The agent retrieves the lead's LinkedIn profile and company website, extracting recent activity and company focus areas.
2. **Angle Identification:** The agent analyzes the research to find a compelling "hook" or angle that connects the prospect's recent activity to the value proposition of your product.
3. **Email Drafting:** The agent drafts a concise, personalized email using a predefined template structure, incorporating the identified angle.
4. **CRM Update:** The agent saves the drafted email to the CRM record and changes the lead status to "Ready for Review."

### 4. Model Routing
- **All Steps:** A capable reasoning model (e.g., GPT-4o or Claude 3.5 Sonnet) is recommended for the entire workflow, as understanding nuance and tone is critical for effective sales outreach.

### 5. Human-in-the-Loop
- **Gatekeeper Pattern (Mandatory):** The agent **never** sends the email directly. A human sales representative must review the draft in the CRM, make any necessary adjustments to the tone, and manually click "Send."

## Example Prompt Snippet (Drafting Phase)

```text
You are an elite B2B sales development representative. Your goal is to write a highly personalized, concise cold email to a prospect.

Here is the research on the prospect and their company:
<prospect_research>
{research_data}
</prospect_research>

Here is our core value proposition:
<value_prop>
{value_proposition}
</value_prop>

Draft an email following these rules:
1. Subject line must be under 5 words and highly relevant.
2. The opening line must reference a specific detail from the research (e.g., a recent post or company milestone).
3. Transition smoothly to our value proposition.
4. End with a low-friction call to action (e.g., asking a relevant question, not asking for a 30-minute call).
5. The entire email must be under 100 words.
6. Do not use generic buzzwords or overly formal language. Write conversationally.
```

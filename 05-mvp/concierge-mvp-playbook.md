# Concierge MVP Playbook

The biggest mistake technical founders make is writing code before securing a pilot. The Concierge MVP (or "Wizard of Oz" MVP) is the antidote.

In a Concierge MVP, you manually perform the tasks that the AI agent will eventually do. The customer experiences the final value proposition, but behind the scenes, you are the algorithm.

## Why Build a Concierge MVP?

1. **Immediate Revenue:** You can start charging on Day 1.
2. **Perfect Training Data:** By doing the work manually, you learn exactly where the edge cases are, which informs your prompt engineering and agent design later.
3. **Zero Technical Debt:** If the idea fails the pilot, you haven't wasted weeks writing code that you now have to delete.

## The Concierge Workflow

### Step 1: The Input Mechanism
Create a simple, frictionless way for the customer to send you the data.
- *Examples:* A dedicated Slack channel, a shared Google Drive folder, an email alias (e.g., invoices@yourdomain.com), or a simple Typeform.

### Step 2: The Manual Processing
When the data arrives, you process it. You can use tools like ChatGPT or Claude manually to speed up your own work, but there is no automated pipeline. 
- *Example:* The customer emails a PDF contract. You download it, upload it to Claude, run your prompt to extract the key clauses, copy the output into a branded Word document, and email it back.

### Step 3: The Delivery
Deliver the result in the exact format the customer expects from the final product.
- *Example:* A daily summary email, a populated Google Sheet, or a formatted report.

## Transitioning to Automation

You do not automate everything at once. You automate the most painful, repetitive parts of the concierge process first.

1. **Phase 1 (100% Manual):** You do everything.
2. **Phase 2 (Scripted):** You write a Python script to handle the API calls to the LLM, but you still trigger the script manually and review the output.
3. **Phase 3 (Agentic):** The system triggers automatically via a webhook, runs the workflow, and only flags you if the confidence score is low.
4. **Phase 4 (Fully Autonomous):** The system runs entirely without human intervention.

*Do not move to Phase 4 until Phase 3 has run flawlessly for at least a week.*

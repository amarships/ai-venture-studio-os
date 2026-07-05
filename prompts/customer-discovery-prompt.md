# Customer Discovery Synthesis Prompt

Use this prompt after you have conducted a discovery call. Feed your raw, messy notes or the transcript into an LLM (Claude 3.5 Sonnet recommended) to extract the structured data you need.

## The Prompt

```text
You are an expert product manager and startup operator. I just conducted a customer discovery interview for a new AI venture. 

Below are my raw notes/transcript from the call:

<raw_notes>
[PASTE YOUR NOTES OR TRANSCRIPT HERE]
</raw_notes>

Your task is to synthesize this information into a structured summary. Do not invent information. If something was not discussed, write "Not discussed."

Please provide the output in the following format:

### 1. The Core Workflow
(List the step-by-step process the user currently takes to complete the task discussed).

### 2. The Primary Pain Points
(Identify the top 2-3 frustrations or bottlenecks mentioned. Include direct quotes if available).

### 3. Quantified Impact
(Extract any numbers related to time lost, money lost, or error rates).

### 4. Current Workarounds
(What tools or manual hacks are they currently using to solve this?)

### 5. AI Wedge Opportunity
(Based on the pain points, where is the highest-leverage opportunity to insert an AI agent into this workflow?)
```

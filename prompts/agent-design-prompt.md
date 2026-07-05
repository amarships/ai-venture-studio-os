# Agent Design Prompt

Use this prompt to generate the initial system prompt for your AI agent.

## The Prompt

```text
You are an expert AI architect. I am designing an autonomous agent to perform a specific workflow.

Here is the goal of the agent:
<agent_goal>
[Describe what the agent needs to do, e.g., "Extract key clauses from a commercial lease agreement and format them into a JSON object."]
</agent_goal>

Here are the tools the agent has access to:
<tools>
[List tools, e.g., "PDF Reader, Calculator"]
</tools>

Write the comprehensive System Prompt for this agent. The prompt must include:
1. **Role & Persona:** (Define who the agent is).
2. **Primary Objective:** (Clear statement of the goal).
3. **Step-by-Step Instructions:** (Exactly how the agent should approach the task).
4. **Constraints & Rules:** (What the agent MUST NOT do, e.g., "Do not hallucinate clauses that are not in the text").
5. **Output Format:** (Specify the exact format required, e.g., JSON schema).

Make the instructions extremely strict and unambiguous.
```

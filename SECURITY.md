# Security Policy

## Supported Versions

Currently, only the latest version of the repository on the `main` branch is actively supported with security updates.

| Version | Supported          |
| ------- | ------------------ |
| main    | :white_check_mark: |

## Reporting a Vulnerability

If you discover a security vulnerability within this repository (e.g., in one of the Python scripts or a suggested prompt that could lead to unintended consequences), please do not open a public issue.

Instead, please send an email to the repository maintainers (or create a private vulnerability report via GitHub). We will review the issue and respond as quickly as possible.

## Best Practices for Users

- **API Keys:** Never hardcode your API keys (e.g., OpenAI, Anthropic) into the scripts provided in this repository. Always use environment variables or secure vault managers.
- **Data Privacy:** When using the templates for customer discovery or agent design, be mindful of PII (Personally Identifiable Information). Ensure you comply with GDPR, CCPA, and other relevant data protection regulations.
- **Agent Execution:** The agent architectures described here are examples. Always implement "Human-in-the-Loop" (HITL) patterns and strict permission boundaries when deploying autonomous agents that interact with external systems or sensitive data.

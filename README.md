# AI Venture Studio OS

> An open-source operating system for building AI-native ventures from idea to paid pilot.

AI Venture Studio OS is a practical, open-source repository containing frameworks, templates, checklists, prompts, scripts, and lightweight tools designed to help you validate, launch, and scale AI-native ventures.

## 🎯 Who this is for

This repository is built for:
- Solo founders and indie hackers
- AI builders and engineers
- Startup studios and accelerators
- Product operators exploring AI opportunities

## 💡 What problem it solves

Building an AI startup is different from building traditional SaaS. Founders often get stuck building complex agentic workflows before validating the core problem, or they burn through token budgets without a clear path to profitability. 

This repository solves this by providing a structured path from **idea → customer discovery → offer → paid pilot → MVP → agent workflows → distribution → scale/kill decision**. It forces you to validate the pain and willingness to pay *before* over-engineering the AI architecture.

## 🗺️ Repo Map

```text
ai-venture-studio-os/
├── 00-overview/             # The venture studio model and how to use this repo
├── 01-thesis/               # Market selection and unfair advantage mapping
├── 02-idea-scoring/         # Idea scorecard and kill criteria
├── 03-customer-discovery/   # Interview scripts and pain mapping
├── 04-offer-design/         # Offer, landing page, and pricing templates
├── 05-mvp/                  # Concierge MVP playbook and feature prioritization
├── 06-agent-workflows/      # Agent design frameworks and risk checklists
├── 07-token-optimization/   # Token budgeting and model routing guides
├── 08-distribution/         # Founder-led sales and content engine templates
├── 09-legal-ip-risk/        # Conflict and data usage checklists
├── 10-metrics/              # Weekly review and PMF scorecard
├── prompts/                 # Ready-to-use prompts for discovery, design, and launch
├── scripts/                 # CLI tools for idea scoring and token budgeting
└── examples/                # Example agent architectures and use cases
```

## 📅 30-Day Usage Plan

Follow this sequence to launch your venture in 30 days:

- **Days 1-3:** Define your thesis (`01-thesis`) and score your top 3 ideas (`02-idea-scoring`). Kill the weak ones.
- **Days 4-10:** Conduct 10+ customer discovery calls (`03-customer-discovery`). Map the exact pain points.
- **Days 11-14:** Design your offer and pricing (`04-offer-design`).
- **Days 15-20:** Pitch a paid pilot to your discovery prospects. Secure at least one commitment.
- **Days 21-25:** Design the agent workflow (`06-agent-workflows`) and build a concierge MVP (`05-mvp`).
- **Days 26-30:** Deliver the pilot, measure token costs (`07-token-optimization`), and prepare for distribution (`08-distribution`).

## 🔄 Example Workflow

1. Run `python scripts/idea_score.py` to evaluate your concept.
2. If the score is high, use `prompts/customer-discovery-prompt.md` to prepare for interviews.
3. Record findings in `03-customer-discovery/pain-map-template.md`.
4. Draft a pilot proposal using `04-offer-design/paid-pilot-template.md`.
5. Design the backend using `06-agent-workflows/agent-design-template.md`.
6. Calculate your margins using `python scripts/token_budget_calculator.py`.

## 🖼️ Templates Preview

*Templates are text-based Markdown files designed for immediate use in Notion, Obsidian, or directly in your IDE.*

## 📊 The Venture Validation Process

```mermaid
graph TD
    A[Idea Generation] --> B{Idea Scoring}
    B -->|Score > 70| C[Customer Discovery]
    B -->|Score < 70| D[Kill Idea]
    C --> E{Pain Validated?}
    E -->|Yes| F[Offer Design]
    E -->|No| D
    F --> G[Pitch Paid Pilot]
    G --> H{Pilot Secured?}
    H -->|Yes| I[Build Concierge MVP]
    H -->|No| J[Pivot Offer or Kill]
    I --> K[Design Agent Workflows]
    K --> L[Token Optimization]
    L --> M[Distribution & Scale]
```

## 🤝 Contribution Guide Summary

We welcome contributions! If you have a framework, template, or script that has helped you build an AI venture, please share it.
1. Fork the repository.
2. Create a feature branch (`git checkout -b feature/new-template`).
3. Commit your changes (`git commit -m 'Add new pricing template'`).
4. Push to the branch (`git push origin feature/new-template`).
5. Open a Pull Request.

See `CONTRIBUTING.md` for full details.

## 🛣️ Roadmap

See the full roadmap of upcoming features and templates below. We are actively working on adding more specific agent examples and advanced token optimization strategies.

## 📄 License

This project is licensed under the MIT License - see the `LICENSE` file for details.

## ⚠️ Disclaimer

The templates, checklists, and frameworks provided in this repository are for informational and educational purposes only. They do not constitute legal, financial, or professional advice. Always consult with a qualified legal professional regarding intellectual property, data usage, conflicts of interest, and regulatory compliance.

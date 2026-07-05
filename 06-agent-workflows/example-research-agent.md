# Example: Market Research Agent

This document outlines the architecture for a Market Research Agent designed to analyze competitors and synthesize industry trends.

## Core Purpose
To autonomously gather data on specified competitors, analyze their product offerings and pricing, and generate a comprehensive market research report.

## Architecture

### 1. Trigger
- **Manual Invocation:** The user inputs a list of competitor URLs or company names via a simple web interface or CLI.

### 2. Tools
The agent is equipped with the following tools:
- **Web Scraper:** To extract text from competitor websites.
- **Search Engine API (e.g., Tavily, Serper):** To find recent news articles, press releases, and reviews about the competitors.

### 3. Workflow Steps
1. **Data Gathering:** The agent uses the Search Engine API to find relevant URLs and the Web Scraper to extract content from those URLs.
2. **Information Extraction:** The agent processes the scraped text to identify key features, pricing models, target audiences, and recent announcements for each competitor.
3. **Synthesis & Formatting:** The agent synthesizes the extracted information into a structured markdown report, highlighting common trends and potential gaps in the market.

### 4. Model Routing
- **Data Gathering & Extraction:** A faster, cheaper model (e.g., Claude 3 Haiku or GPT-4o-mini) is used to process the large volume of scraped text and extract the relevant facts.
- **Synthesis & Formatting:** A more capable reasoning model (e.g., GPT-4o or Claude 3.5 Sonnet) is used to analyze the extracted facts and write the final cohesive report.

### 5. Human-in-the-Loop
- **Post-Execution Review:** The final report is presented to the user for review. The user can optionally provide feedback or request the agent to dive deeper into specific areas.

## Example Prompt Snippet (Synthesis Phase)

```text
You are an expert market analyst. Review the following extracted data about our competitors:
<competitor_data>
{extracted_data}
</competitor_data>

Your task is to synthesize this data into a comprehensive market research report. 
The report must include:
1. An executive summary of the current market landscape.
2. A comparison table of competitor features and pricing.
3. An analysis of emerging trends.
4. Identification of potential market gaps or opportunities for a new entrant.

Format the output in clean, professional Markdown.
```

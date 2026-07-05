# Example: Content Repurposing Agent

This document outlines the architecture for a Content Repurposing Agent designed to transform long-form content (like podcasts or webinars) into short-form social media assets.

## Core Purpose
To maximize the ROI of long-form content by automatically generating optimized posts for platforms like Twitter/X, LinkedIn, and a blog summary.

## Architecture

### 1. Trigger
- **Event-Driven Invocation:** A new video or audio file is uploaded to a specific Google Drive folder or a YouTube URL is provided via a webhook.

### 2. Tools
The agent is equipped with the following tools:
- **Transcription API (e.g., Whisper):** To convert audio/video to text.
- **Publishing API (Optional):** To save drafts directly to a social media scheduling tool (e.g., Buffer, Typefully).

### 3. Workflow Steps
1. **Transcription:** The system sends the media file to the Transcription API to get the raw transcript.
2. **Key Insight Extraction:** The agent analyzes the transcript to identify the top 3-5 most compelling insights, quotes, or stories.
3. **Asset Generation:** The agent generates multiple formats based on the extracted insights:
   - A 5-tweet thread for X.
   - A professional, story-driven post for LinkedIn.
   - A 500-word SEO-optimized blog summary.
4. **Delivery:** The generated assets are saved to a designated Notion page or sent to the publishing tool as drafts.

### 4. Model Routing
- **Key Insight Extraction:** A model with a large context window (e.g., Claude 3.5 Sonnet or GPT-4o) is required to process the entire transcript and identify the most valuable segments.
- **Asset Generation:** The same capable model is used to ensure the tone and formatting match the specific requirements of each platform.

### 5. Human-in-the-Loop
- **Review and Edit:** The generated assets are always saved as drafts. A human content manager reviews the drafts, adjusts the tone if necessary, adds relevant tags or mentions, and schedules the posts.

## Example Prompt Snippet (Extraction Phase)

```text
You are an expert content strategist. Review the following transcript from a recent podcast episode:
<transcript>
{full_transcript}
</transcript>

Your task is to identify the 3 most compelling, counter-intuitive, or actionable insights discussed in this episode.

For each insight, provide:
1. A brief summary of the concept.
2. The exact quote from the transcript that best captures it.
3. Why this insight is valuable to our target audience of [Target Audience].

Format the output as a clear, structured list.
```

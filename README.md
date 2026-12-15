# Sandeep AI Voice

Sandeep AI Voice is a multilingual voice assistant built on the LiveKit Agents Python starter. The first milestone is a **browser-based, user-initiated voice conversation** in English, Telugu, and Hindi.

## What is included

- LiveKit Agents Python runtime and the starter voice pipeline.
- Speech recognition, language-model responses, and text-to-speech through LiveKit Inference.
- Language matching for English, Telugu, and Hindi.
- Clear AI identity disclosure and privacy-focused conversation rules.
- Existing LiveKit simulation workflow and starter project structure.

## Current limitation

This version does **not** place phone calls, read contacts, or dial phone numbers. The agent is currently for browser/Agent Console sessions only.

A future phone/SIP phase must be separately reviewed and managed by an adult administrator. It must require explicit permission from each recipient, disclose that the caller is an AI, respect requests to stop, and prevent spam or repeated unwanted contact. Do not commit phone numbers, recordings, or personal data to this repository.

## Getting started

1. Create a project at [LiveKit Cloud](https://cloud.livekit.io/).
2. Install [uv](https://docs.astral.sh/uv/getting-started/installation/) and the [LiveKit CLI](https://docs.livekit.io/intro/basics/cli/).
3. Link your LiveKit project:

   ```bash
   lk cloud auth
   ```

4. Create a local `.env.local` file containing your LiveKit project credentials:

   ```env
   LIVEKIT_URL=wss://your-project.livekit.cloud
   LIVEKIT_API_KEY=your_api_key
   LIVEKIT_API_SECRET=your_api_secret
   ```

   Keep this file private. Never commit real credentials to GitHub.

5. Install dependencies and run the agent:

   ```bash
   uv sync
   lk agent dev
   ```

6. Open the Agent Console URL printed by the CLI, start a session, and test English, Telugu, and Hindi.

## Cost notes

The source code and LiveKit Agents framework are open source. Realtime hosting, inference, and telephony may have free-tier limits or usage charges. GitHub Actions can run checks and simulations, but it is not a persistent server for live voice sessions.

## Official documentation

- [LiveKit Voice AI quickstart](https://docs.livekit.io/agents/start/voice-ai/)
- [LiveKit Agents documentation](https://docs.livekit.io/agents/)
- [LiveKit telephony documentation](https://docs.livekit.io/telephony/)

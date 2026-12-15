# Sandeep AI Voice

A multilingual browser voice assistant built with LiveKit Agents for English, Telugu, and Hindi.

## Current features

- Python LiveKit voice agent using LiveKit Inference.
- Speech recognition: AssemblyAI.
- Language model: Gemma 4 31B.
- Text-to-speech: Fish Audio S2.1 Pro.
- Browser voice interface in `web/`.
- Backend token endpoint in `server/token_server.py`; LiveKit credentials stay on the server.
- The agent is browser-session only. It does not place phone calls or dial contact numbers.

## Run locally

You need Python 3.11+, [uv](https://docs.astral.sh/uv/getting-started/installation/), and a LiveKit project at [LiveKit Cloud](https://cloud.livekit.io/).

1. Copy `.env.example` to `.env.local` and set the following values privately:

   ```env
   LIVEKIT_URL=wss://your-project.livekit.cloud
   LIVEKIT_API_KEY=your_api_key
   LIVEKIT_API_SECRET=your_api_secret
   FRONTEND_ORIGIN=http://localhost:5173
   ```

2. Install the project dependencies:

   ```bash
   uv sync
   ```

3. In terminal one, start the LiveKit agent:

   ```bash
   uv run python src/agent.py dev
   ```

4. In terminal two, start the token API:

   ```bash
   uv run uvicorn server.token_server:app --host 127.0.0.1 --port 8000
   ```

5. Serve the browser files in `web/` on port 5173 and proxy `/api` to the token API on port 8000. For example, with a local Vite dev server, configure a proxy for `/api`. The browser page expects `POST /api/token`.

   The browser app uses the LiveKit JavaScript SDK from jsDelivr. A production deployment should serve the frontend over HTTPS and place the token API behind the same trusted origin or a narrowly configured CORS origin.

## AI models

The initial model pipeline is already selected:
- AssemblyAI for speech recognition.
- Gemma 4 31B through LiveKit Inference for responses.
- Fish Audio S2.1 Pro for speech generation.

Test all three languages before choosing extra providers. Model availability, quality, and free usage limits can change, and inference may incur usage charges.

## Phone calling

Outbound phone calling is intentionally not implemented or enabled. A future telephony feature must be separately reviewed and managed by an adult administrator, use an approved provider, obtain explicit permission from each recipient, clearly disclose the AI caller, and honor requests to stop. Never use it for spam or repeated unwanted contact.

## Security

- Never commit `.env.local`, API keys, phone numbers, or call recordings.
- The token endpoint grants access only to a short-lived, randomly identified participant in a validated room name.
- Deploy the token service only over HTTPS and configure `FRONTEND_ORIGIN` to the exact frontend origin.
- Add authentication and abuse protection before public deployment.

## Documentation

- [LiveKit Agents](https://docs.livekit.io/agents/)
- [LiveKit voice AI quickstart](https://docs.livekit.io/agents/start/voice-ai/)
- [LiveKit frontends](https://docs.livekit.io/frontends/)

# AI Labour Connect

AI-mediated workforce hiring platform connecting contractors with consenting skilled labourers via two-way AI voice intake, smart matching, outbound AI calling, and zero-overbooking confirmation workflows.

## Quick Start

1. Optional: copy `.env.example` to `.env` and add credentials (or run immediately with built-in local SQLite, Browser Web Speech API, and deterministic NLP fallback):
   ```powershell
   Copy-Item .env.example .env
   ```
2. Start the server using Python 3.14+:
   ```powershell
   & "C:\Users\Dell\AppData\Local\Python\pythoncore-3.14-64\python.exe" server.py
   ```
3. Open `http://127.0.0.1:8000` in Chrome or Edge (recommended for microphone Web Speech API).

## Seeded Test Accounts

- **Admin**: `admin@ailabourconnect.local` / `Admin@123`
- **Contractor**: `rajesh.contractor@example.com` / `Contractor@123`
- **Labourer**: `suresh.electrician@example.com` / `Labour@123`

## Configuring Live Telephony & Voice AI Providers

Set these keys in `.env` (never commit `.env`):

- **Twilio Programmable Voice** (for real outbound PSTN phone calls):
  - `TWILIO_ACCOUNT_SID`
  - `TWILIO_AUTH_TOKEN`
  - `TWILIO_PHONE_NUMBER`
  - `PUBLIC_BASE_URL` (public HTTPS URL pointing to this server, e.g., ngrok or production domain, so Twilio can reach `/api/voice/twiml/outbound-call`, `/api/voice/twiml/gather`, and `/api/voice/twiml/status`)
- **OpenAI Voice & NLP** (optional Whisper STT, GPT extraction, and MP3 TTS):
  - `OPENAI_API_KEY`
- **Google Gemini** (optional requirement extraction):
  - `GEMINI_API_KEY`

When Twilio credentials are unavailable, AI Labour Connect **never fabricates PSTN phone calls**—calls remain honestly `Pending` in `Portal Web-Voice` mode so labourers can test real two-way AI voice mediation directly inside the Labour Dashboard.

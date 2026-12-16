# AI News Brief Agent

Turn any web page, or the day's tech headlines, into a short briefing you can read, listen to or get on Telegram.

![The app with a finished brief](docs/app.png)

*The text in the screenshot is sample text.*

## Quick start (Windows)

1. Install [Python 3.11 or newer](https://www.python.org/downloads/) and tick "Add python.exe to PATH".
2. Get a free Gemini key from [Google AI Studio](https://aistudio.google.com/apikey).
3. Download this repository and double-click **`setup.bat`**. Paste your key when Notepad opens, save, close it, and the app starts.

Telegram and other options are in [SETUP.md](SETUP.md).

## What it does

- **Web page:** paste a link and get a two-paragraph summary.
- **Daily news:** the top five Hacker News headlines plus Bitcoin and Ethereum prices, in a few witty sentences.
- **Play:** hear the brief as an MP3.
- **Send to Telegram:** get it on your phone, on demand or every morning.

```mermaid
flowchart LR
    W[Web page] --> G[Gemini]
    N[Hacker News + CoinGecko] --> G
    G --> T[Brief]
    T --> M[MP3 with gTTS]
    T --> P[Telegram]
```

## Command line

```
python brief_agent.py --url https://example.com/article
python brief_agent.py --daily --telegram
python brief_agent.py --daily --telegram --schedule 08:00
```

The last command keeps running and sends a brief every day at 08:00.

## Good to know

- Your keys stay in `.env`, which git ignores. Never put them in the code.
- Page text goes to Google Gemini and the brief goes to Google's text-to-speech service, so do not use it on private pages.
- It reads normal page text only. Pages behind a login, or built entirely with JavaScript, will not work.
- AI summaries can be wrong. Check the source before relying on one.

[legacy/newsbot.py](legacy/newsbot.py) is the original Telegram script this app grew out of. It is kept for reference only: it uses an older Gemini library and is not maintained.

Run the tests with `python -m pytest`. They never contact a real service.

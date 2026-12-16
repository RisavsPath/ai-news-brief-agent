# Setup

## Windows, automatic

1. Install [Python 3.11 or newer](https://www.python.org/downloads/). Tick **"Add python.exe to PATH"** in the installer.
2. Get the code with **Code > Download ZIP** on GitHub and extract it, or run:
   ```
   git clone https://github.com/RisavsPath/ai-news-brief-agent.git
   ```
3. Double-click **`setup.bat`**. It installs the packages, opens `.env` in Notepad for your key, then starts the app.

After that, use **`run.bat`**.

## Windows, macOS or Linux, by hand

```
python -m pip install -r requirements.txt
cp .env.example .env        # on Windows: copy .env.example .env
python app.py
```

Then put your key in `.env`. On Linux, Tkinter may be a separate package: `sudo apt install python3-tk`. The Play button opens your default player on Windows only; elsewhere, open `daily_brief.mp3` yourself.

## Settings in `.env`

| Name | Needed for | Where to get it |
|---|---|---|
| `GEMINI_API_KEY` | Everything | [Google AI Studio](https://aistudio.google.com/apikey) |
| `TELEGRAM_BOT_TOKEN` | Telegram | Message [@BotFather](https://t.me/BotFather) and send `/newbot` |
| `TELEGRAM_CHAT_ID` | Telegram | Send your bot any message, then open `https://api.telegram.org/bot<token>/getUpdates` and copy `chat.id` |
| `GEMINI_MODEL` | Optional | A different Gemini model name |

Restart the app after changing `.env`.

## If something goes wrong

| Message | Fix |
|---|---|
| Gemini returned HTTP 400 or 403 | The key is wrong or was disabled. Create a new one |
| Gemini returned HTTP 429 | You reached the free limit. Wait and try again |
| The web page has no readable paragraphs | The page needs a login or JavaScript. Try another link |

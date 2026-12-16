import requests
from bs4 import BeautifulSoup
import google.generativeai as genai
from datetime import datetime
import time
import schedule
import os

class DailyBrieferBot:
    def __init__(self, gemini_key, telegram_token, chat_id):
        """Initialize the bot with your credentials."""
        self.gemini_key = gemini_key
        self.telegram_token = telegram_token
        self.chat_id = chat_id
        
        # Setup Gemini AI[cite: 1]
        genai.configure(api_key=gemini_key)
        self.model = genai.GenerativeModel('gemini-1.5-flash')
        print("Daily Briefer Bot initialized![cite: 1]")

    def scrape_news(self):
        """Scrapes the top 5 tech stories from Hacker News[cite: 1]."""
        print("Scraping news stories...[cite: 1]")
        try:
            url = "https://news.ycombinator.com/"
            response = requests.get(url)
            soup = BeautifulSoup(response.content, 'html.parser')
            stories = [item.text for item in soup.find_all('span', class_='titleline')[:5]]
            print(f"Found {len(stories)} stories[cite: 1]")
            return stories
        except Exception as e:
            print(f"! Error scraping news: {e}[cite: 1]")
            return ["Could not fetch news today[cite: 1]"]

    def get_crypto_prices(self):
        """Fetches current BTC and ETH prices[cite: 1]."""
        print("Fetching crypto prices...[cite: 1]")
        try:
            url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=usd&include_24hr_change=true"
            response = requests.get(url)
            data = response.json()
            return {
                'BTC': {'price': data['bitcoin']['usd'], 'change': data['bitcoin']['usd_24h_change']},
                'ETH': {'price': data['ethereum']['usd'], 'change': data['ethereum']['usd_24h_change']}
            }
        except Exception as e:
            print(f"! Error fetching crypto: {e}[cite: 1]")
            return None

    def generate_briefing(self, news, crypto):
        """Uses Gemini AI to generate a witty summary[cite: 1]."""
        print("Generating briefing with AI...[cite: 1]")
        news_text = "\n".join([f"- {story}" for story in news])
        crypto_text = "Unavailable"
        if crypto:
            crypto_text = "\n".join([f"{k}: ${v['price']:,} ({v['change']:.1f}%)" for k, v in crypto.items()])

        prompt = f"Summarize this news and crypto data in a witty, sarcastic tone (max 6 sentences): NEWS: {news_text} CRYPTO: {crypto_text}[cite: 1]"
        
        try:
            response = self.model.generate_content(prompt)
            today = datetime.now().strftime("%A, %B %d, %Y")
            return f"*GOOD MORNING!* \n_{today}_\n\n{response.text}\n\nYour Daily Briefer Bot[cite: 1]"
        except Exception as e:
            return "Error generating briefing today![cite: 1]"

    def send_telegram(self, message):
        """Sends the message to your phone via Telegram[cite: 1]."""
        print("Sending to Telegram...[cite: 1]")
        url = f"https://api.telegram.org/bot{self.telegram_token}/sendMessage"
        data = {'chat_id': self.chat_id, 'text': message, 'parse_mode': 'Markdown'}
        response = requests.post(url, data=data)
        return response.status_code == 200

    def run_daily_briefing(self):
        """Runs the full sequence: Scrape -> Analyze -> Send[cite: 1]."""
        news = self.scrape_news()
        crypto = self.get_crypto_prices()
        briefing = self.generate_briefing(news, crypto)
        success = self.send_telegram(briefing)
        if success:
            print("✓ Briefing sent successfully![cite: 1]")
        return success

# --- EXECUTION BLOCK ---
if __name__ == "__main__":
    # Your credentials integrated
    MY_GEMINI_KEY = "your key"
    MY_TELEGRAM_TOKEN = "your key"
    MY_CHAT_ID = "your chat id"

    # Initialize the Bot[cite: 1]
    bot = DailyBrieferBot(MY_GEMINI_KEY, MY_TELEGRAM_TOKEN, MY_CHAT_ID)

    # Schedule the bot to run at 8:00 AM every day[cite: 1]
    schedule.every().day.at("08:00").do(bot.run_daily_briefing)

    print("Bot is active and waiting for 08:00 AM...[cite: 1]")
    print("Press Ctrl+C to stop.[cite: 1]")
    
    # Run once immediately for testing to make sure everything is linked correctly
    bot.run_daily_briefing()

    while True:
        schedule.run_pending()
        time.sleep(60) # Checks the clock every minute[cite: 1]
import requests
import os
from bs4 import BeautifulSoup
import google.generativeai as genai
from gtts import gTTS
import os


GEMINI_API_KEY = "your key"


genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-2.5-flash')


# SEE 
def scrape_webpage(url):
    print(f"Scraping data from: {url}")
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                          "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }

        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, 'html.parser')
        paragraphs = soup.find_all('p')
        raw_text = " ".join([p.text for p in paragraphs])
        
        clean_text = raw_text[:5000].strip()
        print("Successfully scraped.")
        return clean_text

    except Exception as e:
        print(f"Error scraping webpage: {e}")
        return None
# THINK
def synthesize_data(raw_text):
    print("Passing data to Gemini...")
    
    prompt = f"""
    You are an expert tech analyst hosting a daily radio brief. 
    Read the following raw scraped data and write a highly engaging, 
    concise, 2-paragraph summary of the key findings. 
    Make it sound natural for a text-to-speech engine to read aloud.
    
    Raw Data: {raw_text}
    """
    
    try:
        response = model.generate_content(prompt)
        script = response.text
        print("Synthesis complete.")
        return script
    except Exception as e:
        print(f"Error during AI synthesis: {e}")
        return None

# SPEAK
def speak_summary(script):
    try:
        print("Generating audio using gTTS...")

        # Convert text to speech
        tts = gTTS(text=script, lang='en')

        # Save audio file
        tts.save("daily_brief.mp3")

        print("Audio saved as daily_brief.mp3")

        # Play audio (Windows)
        os.system("start daily_brief.mp3")

    except Exception as e:
        print("Audio generation failed:", e)

# Main execution
if __name__ == "__main__":
    print("Starting.....")
    
    target_url = input("Enter the URL to scrape: ").strip()
    
    # 1. See
    scraped_data = scrape_webpage(target_url)
    
    if scraped_data:
        # 2. Think
        final_script = synthesize_data(scraped_data)
        
        if final_script:
            print("\n GENERATED SCRIPT..")
            print(final_script)
            
            # 3. Speak
            speak_summary(final_script)
            
    print("Script done.")

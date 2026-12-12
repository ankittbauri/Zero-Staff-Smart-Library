import cv2
import pyttsx3
import os
from dotenv import load_dotenv

load_dotenv()

# ১. ভয়েস ইঞ্জিন টেস্ট
print("🔊 ভয়েস ইঞ্জিন চেক করা হচ্ছে...")
engine = pyttsx3.init()
engine.say("Smart Library System Setup Successful.")
engine.runAndWait()

# ২. API Key চেক
api_key = os.getenv("GEMINI_API_KEY")
if api_key:
    print("✅ Gemini API Key সফলভাবে পাওয়া গেছে!")
else:
    print("❌ .env ফাইলে GEMINI_API_KEY পাওয়া যায়নি।")

# ৩. ক্যামেরা টেস্ট
cap = cv2.VideoCapture(0)
if cap.isOpened():
    print("✅ ওয়েবক্যাম সঠিকভাবে কাজ করছে!")
    cap.release()
else:
    print("❌ ওয়েবক্যাম চালু করা যাচ্ছে না।")

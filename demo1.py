import pyautogui
import pyperclip
import time
import os

pyautogui.FAILSAFE = True

# Give user time to prepare
time.sleep(3)

# 1. Open browser via Start Menu (safe method)
pyautogui.press("win")
time.sleep(1)
pyautogui.typewrite("edge", interval=0.05)  # use "chrome" if preferred
time.sleep(1)
pyautogui.press("enter")

# Wait for browser to open
time.sleep(6)

# 2. Go to Google News search
pyautogui.hotkey("ctrl", "l")
time.sleep(0.5)
pyautogui.typewrite(
    "https://news.google.com/search?q=latest%20news\n",
    interval=0.05
)

# Wait for page load
time.sleep(8)

# 3. Select headlines area (mouse drag)
# ⚠️ These coordinates MUST be adjusted for your screen
pyautogui.moveTo(300, 300, duration=1)
pyautogui.dragTo(1200, 800, duration=2, button="left")

# 4. Copy selected text
pyautogui.hotkey("ctrl", "c")
time.sleep(1)

# Get copied text
copied_text = pyperclip.paste()

# 5. Extract top 10 non-empty lines
lines = [line.strip() for line in copied_text.split("\n") if line.strip()]
top_10 = lines[:10]

# 6. Save to text file
output_file = os.path.join(os.getcwd(), "top_10_news_headlines.txt")

with open(output_file, "w", encoding="utf-8") as f:
    for idx, headline in enumerate(top_10, start=1):
        f.write(f"{idx}. {headline}\n")

print(f"✅ Top 10 headlines saved to: {output_file}")
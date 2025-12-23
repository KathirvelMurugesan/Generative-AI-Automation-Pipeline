import requests
from bs4 import BeautifulSoup
from PIL import Image, ImageDraw, ImageFont
import imageio
import os
import textwrap

# -----------------------------
# Setup
# -----------------------------
os.makedirs("output", exist_ok=True)

# -----------------------------
# STEP 1: Scrape trending news
# -----------------------------
url = "https://www.bbc.com/news"
response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
soup = BeautifulSoup(response.text, "html.parser")

headline_tag = soup.find("h3")
headline = headline_tag.text.strip() if headline_tag else "Trending World News"

# -----------------------------
# STEP 2: Generate script
# -----------------------------
script = f"""
Breaking News!
{headline}
This topic is currently trending worldwide.
Stay informed with the latest updates.
"""

# -----------------------------
# STEP 3: Generate image frame
# -----------------------------
img = Image.new("RGB", (1280, 720), color=(10, 10, 10))
draw = ImageDraw.Draw(img)

wrapped_text = "\n".join(textwrap.wrap(script, 35))
font = ImageFont.load_default()

draw.multiline_text(
    (100, 200),
    wrapped_text,
    fill=(255, 255, 255),
    font=font,
    spacing=12
)

frame_path = "output/frame_1.png"
img.save(frame_path)

# -----------------------------
# STEP 4: Create REAL VIDEO (MP4)
# -----------------------------
video_path = "output/news_video.mp4"
writer = imageio.get_writer(video_path, fps=24)

# Repeat same frame to simulate 30 seconds video
for _ in range(24 * 30):  # 30 seconds
    writer.append_data(imageio.imread(frame_path))

writer.close()

# -----------------------------
# Save script
# -----------------------------
with open("output/script.txt", "w", encoding="utf-8") as f:
    f.write(script.strip())

print("✅ REAL VIDEO GENERATED SUCCESSFULLY")
print("📁 Output files:")
print(" - frame_1.png")
print(" - script.txt")
print(" - news_video.mp4")

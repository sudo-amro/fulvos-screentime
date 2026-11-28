# report.py
import os
import random
import requests

webhook = os.environ["DISCORD_WEBHOOK"]

labels = ["Instagram", "YouTube", "TikTok"]
first = random.randint(0, 60)
second = random.randint(0, 60 - first)
minutes = [first, second, 60 - first - second]
random.shuffle(minutes)

embed = {
    "title": "Fulvo's Screentime Report (1 hour)",
    "color": 0x5865F2,
    "fields": [
        {"name": label, "value": f"{value} mins", "inline": True}
        for label, value in zip(labels, minutes)
    ],
    "footer": {"text": "His DM's are open btw."}
}

payload = {
    "username": "ScreenTime Report",
    "avatar_url": "https://imgs.search.brave.com/2DNbF7EnGi8uKy8SqBEPjUOqRE2K2k7mecxHoCNAetw/rs:fit:860:0:0:0/g:ce/aHR0cHM6Ly9pY29u/cy52ZXJ5aWNvbi5j/b20vcG5nL28vc3lz/dGVtL2lvcy1zeXN0/ZW0tc2V0dGluZ3Mt/aWNvbi9zY3JlZW4t/dGltZS5wbmc",
    "embeds": [embed]
}

response = requests.post(webhook, json=payload, timeout=15)
response.raise_for_status()

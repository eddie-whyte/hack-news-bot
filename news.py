import json, os, time
import feedparser, requests

WEBHOOK = os.environ["DISCORD_WEBHOOK"]
FEEDS = {
    "The Hacker News": "https://feeds.feedburner.com/TheHackersNews",
    "BleepingComputer": "https://www.bleepingcomputer.com/feed/",
    "Krebs on Security": "https://krebsonsecurity.com/feed/",
    "The Record": "https://therecord.media/feed",
    "Schneier": "https://www.schneier.com/feed/atom/",
}
SEEN_FILE = "seen.json"

try:
    seen = json.load(open(SEEN_FILE))
except FileNotFoundError:
    seen = []

for name, url in FEEDS.items():
    feed = feedparser.parse(url)
    for entry in feed.entries[:3]:
        if entry.link in seen:
            continue
        requests.post(WEBHOOK, json={
            "username": "Hack News",
            "content": f"**{name}**\n{entry.title}\n{entry.link}",
        })
        seen.append(entry.link)
        time.sleep(1)

json.dump(seen[-500:], open(SEEN_FILE, "w"))

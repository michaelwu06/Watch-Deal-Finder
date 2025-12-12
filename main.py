import praw
import requests
import time
import os

# Reddit API setup (make sure you've set your env variables correctly)
reddit = praw.Reddit(client_id="toeS9JgHPptllJ0xQXjSxg",
                     client_secret=os.environ['reddit'],
                     user_agent="watch-deal-bot")

# Discord webhook URL
WEBHOOK_URL = os.environ['Discord Webhook']

# Subreddits and keywords
subreddits = ["Watchexchange", "Watchexchangecanada", "Chinesewatches"]
keywords = [
    "san martin", "cronos", "ixdao", "sugess", "baltany", "watchdives",
    "seestern", "steeldive", "orient", "citizen"
]

# Track seen posts
seen_ids = set()


def send_to_discord(message):
    data = {"content": message}
    requests.post(WEBHOOK_URL, json=data)


def check_deals():
    print("Checking for new deals...")
    for post in reddit.subreddit("+".join(subreddits)).new(limit=50):
        if post.id not in seen_ids:
            title = post.title.lower()
            matched_keywords = [kw for kw in keywords if kw in title]

            # Check specifically r/chinesewatches for this flair
            if (post.subreddit.display_name.lower() == "chinesewatches" and
                    post.link_flair_text != "For Sale (Datestamp in 1st pic)"):
                continue

            if matched_keywords:
                message = f"🔔 **New Watch Deal in r/{post.subreddit.display_name}!**\n{post.title}\n{post.url}"
                send_to_discord(message)
                print(
                    f"✅ Match found: {post.title} | Keywords: {matched_keywords}"
                )
            seen_ids.add(post.id)


# Main loop
while True:
    check_deals()
    time.sleep(600)  # 600 seconds = 10 minutes

import requests
from send_email import send_email

topic = "tesla"
api_key = "3c1bacfc545f4c83b0003e0172dcd86e"
url = ("https://newsapi.org/v2/everything?"
       "q={topic}&"
       "from=2026-05-18&sortBy=publishedAt&"
       "apiKey=3c1bacfc545f4c83b0003e0172dcd86e&"
       "language=en")

# Make request
request = requests.get(url)

# Get a dictionary of data
content = request.json()

# Access the article titles and description
body = "Subject: Today's News\n\n"

# can only concatenate str (not "NoneType") to str
# for article in content["articles"]:
#       if article["title"] is not None:
#              body = body + article["title"] + "\n" \
#              + article["description"] \
#              + "\n"+ article["url"] or "" + 2*"\n"


for article in content["articles"][:20]:
    title = article.get("title") or ""
    description = article.get("description") or ""
    url = article.get("url") or ""

    body += f"{title}\n{description}\n{url}\n\n"

body = body.encode("utf-8")
send_email(message=body)
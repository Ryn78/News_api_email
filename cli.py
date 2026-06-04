import requests
from send_email import send_email

api_key = "3c1bacfc545f4c83b0003e0172dcd86e"
url = ("https://newsapi.org/v2/everything?q=tesla&"
       "from=2026-05-04&sortBy=publishedAt&apiKey="
       "3c1bacfc545f4c83b0003e0172dcd86e")

# Make request
request = requests.get(url)

# Get a dictionary of data
content = request.json()

# Access the article titles and description
body = ""
for article in content["articles"]:
       if article["title"] is not None:
              body = body + article["title"] + "\n" + article["description"] + 2*"\n"

body = body.encode("utf-8")
send_email(message=body)
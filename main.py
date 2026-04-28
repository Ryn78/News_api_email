import requests
from send_email import send_email

api_key = "3c1bacfc545f4c83b0003e0172dcd86e"
url = ("https://newsapi.org/v2/everything?q=tesla&"
       "from=2026-03-28&sortBy=publishedAt&apiKey="
       "3c1bacfc545f4c83b0003e0172dcd86e")

# Make request
request = requests.get(url)

# Get a dictionary with data
content = request.json()

# Access the article titles and description
body = ""
for article in content["articles"]:
       title = article.get("title")
       description = article.get("description")

       if title and description:
              body += title + "\n" + description + 2*"\n"

body = body.encode("utf-8")
send_email(message=body)
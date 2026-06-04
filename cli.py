import requests

api_key = "3c1bacfc545f4c83b0003e0172dcd86e"
url = ("https://newsapi.org/v2/everything?q=tesla&"
       "from=2026-05-04&sortBy=publishedAt&apiKey="
       "3c1bacfc545f4c83b0003e0172dcd86e")

# Make request
request = requests.get(url)

# Get a dictionary of data
content = request.json()

# Access the article titles and description
for article in content["articles"]:
       print(article["title"])
       print(article["description"])

import requests #pip install requests



query=input("what news you want to see")
api="API_key"





url=f"https://newsapi.org/v2/everything?q={query}&from=2026-06-20&sortBy=publishedAt&apiKey="
print(url)

r=requests.get(url)
data=r.json()

articles= data["articles"]
for index, article in enumerate (articles):
    print(index+1,article["title"],article["url"])
    print("***************************************************************************\n")

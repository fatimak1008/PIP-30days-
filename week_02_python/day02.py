#program 1
import requests

url = "https://jsonplaceholder.typicode.com/posts"

response = requests.get(url)

print("Status Code:", response.status_code)

if response.status_code == 200:
    posts = response.json()

    for post in posts[:5]:
        print("\nPost ID:", post["id"])
        print("Title:", post["title"])
        print("Body:", post["body"])
else:
    print("Failed to fetch data")

    #program 2
    import requests

url = "https://jsonplaceholder.typicode.com/posts"

response = requests.get(url)

print("Status Code:", response.status_code)

if response.status_code == 200:
    posts = response.json()

    for post in posts[:5]:
        print("\nPost ID:", post["id"])
        print("Title:", post["title"])
        print("Body:", post["body"])
else:
    print("Failed to fetch data")
    #program 3
    import requests

url = "https://jsonplaceholder.typicode.com/posts"

data = {
    "title": "Learning Python API",
    "body": "Practicing JSON and REST API",
    "userId": 1
}

response = requests.post(url, json=data)

print("Status Code:", response.status_code)

if response.status_code == 201:
    print("Data submitted successfully!")
    print("Server Response:")
    print(response.json())
else:
    print("Request failed")
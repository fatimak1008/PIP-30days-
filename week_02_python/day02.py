#program 1
import requests

url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url)

print("Status Code:", response.status_code)

if response.status_code == 200:
    users = response.json()

    for user in users:
        print("Name:", user["name"])
        print("Email:", user["email"])
        print("-" * 30)
else:
    print("Failed to fetch data")

#Program 2
import requests

url = "https://jsonplaceholder.typicode.com/posts"

data = {
    "title": "Python Practice",
    "body": "Learning REST API",
    "userId": 1
}

response = requests.post(url, json=data)

print("Status Code:", response.status_code)
print("Response Data:", response.json())

# Program 3
import requests

urls = [
    "https://jsonplaceholder.typicode.com/posts/1",
    "https://jsonplaceholder.typicode.com/posts/99999"
]

for url in urls:

    response = requests.get(url)

    print("URL:", url)
    print("Status Code:", response.status_code)

    if response.status_code == 200:
        print("Success! Data received.")

    elif response.status_code == 404:
        print("Resource not found.")

    elif response.status_code == 500:
        print("Server error.")

    else:
        print("Other response.")

    print("-" * 40)

    #Program 2

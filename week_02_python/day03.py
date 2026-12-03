#program 1
import requests  # Import requests library to call APIs
import os  # Import os to read environment variables
from dotenv import load_dotenv  # Import dotenv to load secret values

load_dotenv()  # Load variables from the .env file

# Read API key from environment variable
api_key = os.getenv("API_KEY")

# Check whether API key is available
if not api_key:
    print("API key is missing. Check your .env file.")

else:
    # API endpoint that displays received request headers
    url = "https://httpbin.org/headers"

    # Pass API key through request headers
    headers = {
        "X-API-Key": api_key
    }

    try:
        # Send GET request with API key
        response = requests.get(url, headers=headers, timeout=10)

        # Check HTTP response status
        response.raise_for_status()

        # Convert response JSON into Python dictionary
        data = response.json()

        # Display the response
        print("API Key Authentication Header Sent Successfully")
        print(data)

    except requests.exceptions.RequestException as error:
        # Handle API connection and HTTP errors
        print("API Error:", error)

        #program 2
        import requests  # Import requests library

# Create a demo access token
token = "demo_access_token_123"

# API endpoint that displays request headers
url = "https://httpbin.org/headers"

# Create Authorization header with Bearer token
headers = {
    "Authorization": f"Bearer {token}"
}

try:
    # Send GET request with bearer token
    response = requests.get(
        url,
        headers=headers,
        timeout=10
    )

    # Check whether request was successful
    response.raise_for_status()

    # Convert JSON response into Python dictionary
    data = response.json()

    # Display response
    print("Bearer Token Sent Successfully")
    print(data)

except requests.exceptions.Timeout:
    # Handle request timeout
    print("Request timed out")

except requests.exceptions.HTTPError as error:
    # Handle HTTP errors
    print("HTTP Error:", error)

except requests.exceptions.RequestException as error:
    # Handle other request errors
    print("Connection Error:", error)

    #program 3 

    import requests  # Import requests library
import time  # Import time for retry delay

# API endpoint that intentionally returns server error 503
url = "https://httpbin.org/status/503"

# Set maximum number of attempts
max_retries = 3

# Repeat request until successful or attempts are exhausted
for attempt in range(1, max_retries + 1):

    try:
        print("Attempt:", attempt)

        # Send GET request with 5-second timeout
        response = requests.get(url, timeout=5)

        # Raise exception for unsuccessful HTTP status
        response.raise_for_status()

        # Display success message
        print("API request successful!")

        # Stop retrying after success
        break

    except requests.exceptions.Timeout:
        # Handle timeout error
        print("Request timed out")

    except requests.exceptions.HTTPError as error:
        # Handle HTTP errors such as 404 and 503
        print("HTTP Error:", error)

        # Retry only temporary server errors or rate limiting
        if response.status_code not in [429, 500, 502, 503, 504]:
            break

    except requests.exceptions.ConnectionError:
        # Handle network connection errors
        print("Connection failed")

    except requests.exceptions.RequestException as error:
        # Handle other request errors
        print("API Error:", error)
        break

    # Retry if attempts are still available
    if attempt < max_retries:
        print("Retrying after 2 seconds...")
        time.sleep(2)

    else:
        # Display message after all attempts fail
        print("Maximum retries reached. API request failed.")
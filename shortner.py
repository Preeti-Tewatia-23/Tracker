import requests

def shorten_url(long_url):
    api_url = f"https://tinyurl.com/api-create.php?url={long_url}"
    response = requests.get(api_url)
    if response.status_code == 200:
        return response.text
    else:
        return "❌ Error shortening the URL."

if __name__ == "__main__":
    url = input("🔗 Enter the long URL: ")
    short_url = shorten_url(url)
    print("✅ Short URL:", short_url)

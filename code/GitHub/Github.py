import requests
import time

# GitHub API Base URL
BASE_URL = "https://api.github.com"

# Optionally, include your GitHub Personal Access Token for higher rate limits
TOKEN = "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"  # Replace with your token or set to None

# Headers with Authorization if Token is available
HEADERS = {"Authorization": f"token {TOKEN}"} if TOKEN else {}

def get_github_users(per_page=10, page=1):
    """Fetch a list of GitHub users."""
    url = f"{BASE_URL}/users"
    params = {"per_page": per_page, "page": page}
    response = requests.get(url, headers=HEADERS, params=params)

    if response.status_code == 200:
        return response.json()
    else:
        print(f"Error fetching users: {response.status_code}, {response.json()}")
        return []

def repo_details(username):
    """Fetch repository details for a user."""
    url = f"{BASE_URL}/users/{username}/repos"
    response = requests.get(url, headers=HEADERS)

    if response.status_code == 200:
        data = response.json()
        total_stars = 0
        total_forks = 0
        languages = set()
        for repo in data:
            stargazers = repo["stargazers_count"]
            language = repo["language"]
            forks = repo["forks_count"]
            total_stars += stargazers
            total_forks += forks
            if language:
                languages.add(language)
        return total_stars, languages, total_forks
    else:
        print(f"Error fetching repositories for {username}: {response.status_code}")
        return []
def get_user_details(username):
    """Fetch user details (followers count & repository count) in one API call."""
    url = f"{BASE_URL}/users/{username}"
    response = requests.get(url, headers=HEADERS)

    if response.status_code == 200:
        data = response.json()
        stargazers, languages, forks = repo_details(username)
        return {
            "Username": username,
            "Name": data.get("name", ""),
            "X_handle": data.get("twitter_username", "Not available"),
            "E-mail": data.get("email", "Not available"),
            "Followers": data.get("followers", 0),
            "Repositories": data.get("public_repos", 0),
            "Total Stars": stargazers,
            "Languages": languages,
            "Total Forks": forks,
            "Profile URL": data.get("html_url", ""),
        }
    else:
        print(f"Error fetching data for {username}: {response.status_code}")
        return None


users = get_github_users(per_page=10)  # Fetch 10 users (Adjust as needed)
        
user_data = []
for user in users:
    username = user["login"]
    user_details = get_user_details(username)

    user_data.append({
        "User_details": user_details
    })
    
    time.sleep(1)  # Rate limit handling
    break
print(user_data)
    
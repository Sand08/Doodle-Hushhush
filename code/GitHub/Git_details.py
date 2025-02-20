import pandas as pd
import numpy as np
import requests
import time
import os
import csv

df = pd.read_csv("/Users/sandeepsharma/Desktop/bdp-oct24-exam-bdp_oct24_group2/git_data_url_only.csv")
# Extract GitHub usernames from the URLs
df["github_username"] = df["github_url"].dropna().apply(lambda url: url[19:] if isinstance(url, str) else None)


# GitHub API Base URL
BASE_URL = "https://api.github.com"

# Optionally, include your GitHub Personal Access Token for higher rate limits
TOKEN = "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"  # Replace with your token or set to None

# Headers with Authorization if Token is available
HEADERS = {"Authorization": f"token {TOKEN}"} if TOKEN else {}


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
        return [username,data.get("name", "Not available"),data.get("twitter_username", "Not available"),data.get("email", "Not available"), data.get("followers", 0),data.get("public_repos", 0),stargazers,languages,forks]   
    else:
        print(f"Error fetching data for {username}: {response.status_code}")
        return None


users = df["github_username"]  

        
user_data = []
for user in users:
    username = user
    user_details = get_user_details(username)
    if user_details:
        user_data.append(user_details)
    
    time.sleep(1)  # Rate limit handling
    print(f'Got deets for {username}')
    

print(f'Length of user data fetched: {len(user_data)}')
print(user_data)

# Output file path
output_file_path = "New_Github_data.csv"

# Check if file exists
file_exists = os.path.isfile(output_file_path)

# Writing to CSV
with open(output_file_path, mode="a", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    
    # Write header only if file does not exist
    if not file_exists:
        writer.writerow(["Username", "Name", "Twitter Handle", "E-mail", "Followers", "Repositories", "Total Stars", "Languages", "Total Forks"])
    
    for user in user_data:
        # Writing data rows
        writer.writerow(user)

print(user_data)
    
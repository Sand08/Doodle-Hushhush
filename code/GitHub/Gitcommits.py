import requests

GITHUB_USERNAME = "mojombo"
API_BASE_URL = "https://api.github.com"
HEADERS = {"Accept": "application/vnd.github.v3+json"}

# Get all public repositories of the user
repos_url = f"{API_BASE_URL}/users/{GITHUB_USERNAME}/repos"
repos_response = requests.get(repos_url, headers=HEADERS).json()

commits_by_user = {}
total_commits = 0
for repo in repos_response:
    repo_name = repo["name"]
    commits_url = f"{API_BASE_URL}/repos/{GITHUB_USERNAME}/{repo_name}/commits?author={GITHUB_USERNAME}"
    
    commits_response = requests.get(commits_url, headers=HEADERS).json()
    
    if isinstance(commits_response, list):  # If valid response
        commits_by_user[repo_name] = [
            {
                "commit_message": commit["commit"]["message"],
                "date": commit["commit"]["author"]["date"],
                "url": commit["html_url"],
            }
            for commit in commits_response
        ]

# Print commit data
for repo, commits in commits_by_user.items():
    print(f"\nCommits in {repo}:")
    for commit in commits:
        print(f"- {commit['commit_message']} ({commit['date']}) {commit['url']}")

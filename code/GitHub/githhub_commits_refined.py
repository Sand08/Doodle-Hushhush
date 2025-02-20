import requests

GITHUB_USERNAME = "mojombo"
API_BASE_URL = "https://api.github.com"
HEADERS = {"Accept": "application/vnd.github.v3+json"}

# Keywords to exclude from commit messages
EXCLUDED_KEYWORDS = [
    "readme", "documentation", "merge", "whitespace", "formatting", "typo", "fix typo",
    "update docs", "docstring", "comment", "lint", "code style", "style fix", "indentation",
    "autoformat", "auto-generated", "changelog", "version bump", "dependency update",
    "bump version", "refactor", "reformat", "prettier", "eslint", "pylint", "spellcheck",
    "trailing spaces", "fix lint", "cleanup", "code cleanup", "fix formatting",
    "restructure docs", "adjust comments", "fix comments"
]

# Get all public repositories of the user
repos_url = f"{API_BASE_URL}/users/{GITHUB_USERNAME}/repos"
repos_response = requests.get(repos_url, headers=HEADERS).json()
print(repos_response) 
commits_by_user = {}
total_commits = 0

for repo in repos_response:
    repo_name = repo["name"]
    commits_url = f"{API_BASE_URL}/repos/{GITHUB_USERNAME}/{repo_name}/commits?author={GITHUB_USERNAME}"
    
    commits_response = requests.get(commits_url, headers=HEADERS).json()

    if isinstance(commits_response, list):  # If valid response
        meaningful_commits = []
        
        for commit in commits_response:
            commit_message = commit["commit"]["message"].lower()  # Convert to lowercase for case-insensitive filtering
            
            # Check if the commit message contains any excluded keywords
            if not any(keyword in commit_message for keyword in EXCLUDED_KEYWORDS):
                meaningful_commits.append(
                    {
                        "commit_message": commit["commit"]["message"],
                        "date": commit["commit"]["author"]["date"],
                        "url": commit["html_url"],
                    }
                )
        
        # Store only meaningful commits
        if meaningful_commits:
            commits_by_user[repo_name] = meaningful_commits
            total_commits += len(meaningful_commits)

#Print commit data
for repo, commits in commits_by_user.items():
    print(f"\nCommits in {repo}:")
    for commit in commits:
        print(f"- {commit['commit_message']} ({commit['date']}) {commit['url']}")

print(f"\nTotal meaningful commits by {GITHUB_USERNAME}: {total_commits}")
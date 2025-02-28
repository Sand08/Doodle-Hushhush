from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
import utilities
import sqlite3
import requests
import ast

BASE_URL = "https://api.github.com"
# Optionally, include your GitHub Personal Access Token for higher rate limits
TOKEN = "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"  # Replace with your token or set to None

# Headers with Authorization if Token is available
HEADERS = {"Authorization": f"token {TOKEN}"} if TOKEN else {}

top_languages = ["Java", "Python", "JavaScript (TypeScript)", "C#", "Go (Golang)"]



path = r"C:\Users\Varsha\OneDrive\Desktop\Binhvu\chromedriver-win64\chromedriver.exe"
# Set up the Selenium WebDriver
service = Service(path)

# options.add_argument("--headless")
global driver 
driver = webdriver.Chrome(service=service)


def accept_cookies(driver):
    try:
        cookie_button = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.ID, "onetrust-accept-btn-handler"))  
    )
        cookie_button.click()
    except Exception as e:
        print("No cookie banner found.")

# Initialize the Selenium Chrome driver.
# Make sure that the chromedriver is installed and in your PATH.

driver = webdriver.Chrome()


def extract_github_link(stackoverflow_link):
    """
    Navigates to the given profile URL and returns the GitHub link found on the page.
    If the GitHub link cannot be found within 10 seconds, returns None.
    """
    driver.get(stackoverflow_link)
    try:
        # Wait up to 10 seconds for the GitHub link element to load.
        github_element = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(
                (By.XPATH, '//a[@rel="me" and contains(@href, "github.com")]')
            )
        )
        return True, github_element.get_attribute('href')
    except Exception as e:
        print(f"Error fetching GitHub link from {stackoverflow_link}: {e}")
        return False, "Not Found"
    



def view_users():
    with utilities.cursor_handler(utilities.con) as cur:
        query = "SELECT * FROM GITHUB_USER"
        rows = utilities.db_select(cur, query)
        for row in rows:
            print(row)

    return None


def repo_details(username):
    """Fetch repository details for a user."""
    url = f"{BASE_URL}/users/{username}/repos"
    response = requests.get(url, headers=HEADERS)

    if response.status_code == 200:
        data = response.json()
        total_stars = 0
        total_forks = 0
        glanguages = set()
        for repo in data:
            stargazers = repo["stargazers_count"]
            glanguage = repo["language"]
            forks = repo["forks_count"]
            total_stars += stargazers
            total_forks += forks
            if glanguage:
                glanguages.add(glanguage)
                count_languages = len(set(top_languages).intersection(glanguages))
        return total_stars, count_languages, total_forks
    else:
        print(f"Error fetching repositories for {username}: {response.status_code}")
        return 0,0,0





with utilities.cursor_handler(utilities.con) as cur:
    try:
        # Fetch the file
        query = (f"SELECT USERID,STACKOVERFLOW_LINK FROM STACKOVERFLOW_USER")
        file_data = utilities.db_select(cur, query)
        print("Data from stack table in database: ")
        print(file_data)
        
        for each in file_data:
            print(f'Getting GitHub link for user {each[0]}')
            flag, git_lnk = extract_github_link(each[-1])

            if flag:

                username = git_lnk[19:]
                url = f"{BASE_URL}/users/{username}"
                response = requests.get(url, headers=HEADERS)

                if response.status_code == 200:
                    data = response.json()
                    stargazers, languages, forks = repo_details(username)
                    print("data got for languages from func: ",languages)
                    name, twitter_handle, email, followers, repos = data.get("name", "Not available"),data.get("twitter_username", "Not available"),data.get("email", "Not available"), data.get("followers", 0),data.get("public_repos", 0) 
                else:
                    print(f"Error fetching data for {username}: {response.status_code}")
                    name, twitter_handle, email, followers, repos,stargazers,languages,forks = "Error","Error","Error",0,0,0,0,0

                # Write the file
                with utilities.cursor_handler(utilities.con) as cur:
                    try:
                        query = (f"SELECT USERID FROM GITHUB_USER WHERE USERID = {each[0]}")
                        rows = utilities.db_select(cur, query)
                    except:
                        rows=[]
                    
                    if len(rows)>0:
                        print(f'{each[0]} already exists in the table')
                    else:
                        print(f"Inserting {each[0]} and {git_lnk} into GITHUB_USER table")
                        query = f"INSERT INTO GITHUB_USER VALUES ({each[0]}, '{username}', '{name}', '{twitter_handle}', '{email}', {followers}, {repos},{stargazers},{languages},{forks},'{git_lnk}')"
                        utilities.insert_db(cur, query)
            else:
                continue

    except Exception as e:
        print("Error:", e)

view_users()

# Clean up and close the browser once done
driver.quit()


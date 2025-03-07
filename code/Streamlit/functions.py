from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import re
import time
import requests
import csv
import os
import utilities


chrome_path = r"C:\Users\Varsha\OneDrive\Desktop\Binhvu\chromedriver-win64\chromedriver.exe"

#Accepting cookies
def accept_cookies(driver):
    try:
        cookie_button = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.ID, "onetrust-accept-btn-handler"))
    )
        cookie_button.click()
    except Exception as e:
        print("No cookie banner found.")


class Stackoverflow_user:
    def __init__(self,uid,name,reputation,sb,gb,tc,lnk):
        self.uid = uid 
        self.name = name
        self.reputation = reputation
        self.silver_badges = sb
        self.gold_badges = gb
        self.tags_count = tc
        self.link = lnk
        return None
    
    def display(self):
        print(f'User id: {self.uid}, Name: {self.name}, Reputation: {self.reputation}, Silver Badges: {self.silver_badges}, Gold Badges: {self.gold_badges}, Tags: {self.tags_count}, Stackoverflow link: {self.link} ')
        return None


class Stackoverflow:
    def __init__(self,database):
        self.collective_tags = {
        "Google Cloud Collective": ["google-cloud-platform", "gcp", "firebase", "bigquery", "google-cloud-functions"],
        "AWS Collective": ["aws", "amazon-web-services", "aws-lambda", "s3", "ec2"],
        "Microsoft Azure Collective": ["azure", "azure-devops", "azure-functions", "azure-active-directory", "azure-storage"],
        "GitHub Collective": ["github", "github-actions", "github-pages", "github-api", "github-desktop"],
        "Docker Collective": ["docker", "docker-compose", "dockerfile", "docker-swarm", "docker-registry"],
        "Kubernetes Collective": ["kubernetes", "kubernetes-pod", "kubernetes-helm", "kubernetes-ingress", "k3s"],
        "React Collective": ["reactjs", "react-hooks", "react-router", "redux", "next.js"],
        "Python Collective": ["python", "pandas", "numpy", "django", "flask"],
        "JavaScript Collective": ["javascript", "node.js", "express", "vue.js", "angular"],
        "Java Collective": ["java", "spring", "spring-boot", "hibernate", "maven"]
    }
        # Flatten the list of all collective tags
        self.all_collective_tags = set(tag for tags in self.collective_tags.values() for tag in tags)
        self.service = Service(chrome_path)
        self.options = Options()
        self.driver = webdriver.Chrome(service=self.service)
        self.url = "https://stackoverflow.com/users?page=1&tab=reputation&filter=all"
        self.database = database
        return None
    



    #Getting user details
    def get_stack_users(self, page_num):
        print('inside get stack users')
        users = self.driver.find_elements(By.CLASS_NAME,"user-details")
        for user in users:
            name_element = user.find_element(By.TAG_NAME, "a")
            link = name_element.get_attribute('href')
            name = name_element.text
            match = re.search(r"/users/(\d+)/", link)
            uid = int(match.group(1))
            
            api = f"https://api.stackexchange.com/2.3/users/{uid}?site=stackoverflow"
            print(api)
            time.sleep(5)
            response = requests.get(api)
            time.sleep(2)
            # Check if request is successful
            if response.status_code == 200:
                data = response.json()  
                #Getting stackoverflow data points
                reputation = data["items"][0]["reputation"]
                try:
                    silver_badges = data["items"][0]["badge_counts"]["silver"]
                except:
                    silver_badges=0
                try:
                    gold_badges = data["items"][0]["badge_counts"]["gold"]
                except:
                    gold_badges = 0
                try:
                    tags = data["items"][0]["collectives"][0]["collective"]["tags"]
                    common_tags = self.all_collective_tags.intersection(set(tags))
                    tags_count = len(common_tags)
                except:
                    tags_count = 0

            else:
                print("API request failed with status code:", response.status_code)
            
            s_user = Stackoverflow_user(uid,name,reputation,silver_badges,gold_badges,tags_count,link)

            #Check if user already exists in the database
            with utilities.cursor_handler(utilities.con) as cur:
                print("Inside context")
                try:
                    query = f"SELECT * FROM {self.database} WHERE USERID = {s_user.uid} AND PAGE_NUMBER = {page_num}"
                    rows = utilities.db_select(cur, query)
                except:
                    rows = []
                if len(rows) > 0:
                    print("User already exists in the database")
                    continue
                else:
                    print("Inserting User")
                    query = f"INSERT INTO {self.database} VALUES ({s_user.uid}, '{s_user.name}', {s_user.reputation}, {s_user.silver_badges}, {s_user.gold_badges}, {s_user.tags_count}, '{s_user.link}',{page_num})"
                    utilities.insert_db(cur, query)

            s_user.display()
            time.sleep(3)
            
            
        return None

    def view_stack_users(self):
        with utilities.cursor_handler(utilities.con) as cur:
            query = f"SELECT * FROM {self.database}"
            rows = utilities.db_select(cur, query)
            for row in rows:
                print(row)

        return None



class Github_user:
    def __init__(self,uid,username,name,twitter,email,followers,repos,stars,languages,forks,git_lnk):
        self.userid = uid
        self.username = username
        self.name = name
        self.twitter_handle = twitter
        self.email = email
        self.followers = followers
        self.repos = repos
        self.stars = stars
        self.languages = languages
        self.forks = forks
        self.gitlnk = git_lnk


class Github:
    def __init__(self,database):
        #GITHUB FUNCTIONS
        self.BASE_URL = "https://api.github.com"
        # Optionally, include your GitHub Personal Access Token for higher rate limits
        self.TOKEN = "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"  # Replace with your token or set to None
        # Headers with Authorization if Token is available
        self.HEADERS = {"Authorization": f"token {self.TOKEN}"} if self.TOKEN else {}
        self.top_languages = ["Java", "Python", "JavaScript (TypeScript)", "C#", "Go (Golang)"]
        self.service = Service(chrome_path)
        self.driver = webdriver.Chrome(service=self.service)
        self.database = database
        pass


    def extract_github_link(self, stackoverflow_link):
        """
        Navigates to the given profile URL and returns the GitHub link found on the page.
        If the GitHub link cannot be found within 10 seconds, returns None.
        """
        self.driver.get(stackoverflow_link)
        try:
            # Wait up to 10 seconds for the GitHub link element to load.
            github_element = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located(
                    (By.XPATH, '//a[@rel="me" and contains(@href, "github.com")]')
                )
            )

            flag = True
            git = github_element.get_attribute('href')
            
        except Exception as e:
            print(f"Error fetching GitHub link from {stackoverflow_link}: {e}")
            flag = False
            git = "Not Found"
        return flag, git

    def view_git_users(self):
        with utilities.cursor_handler(utilities.con) as cur:
            query = f"SELECT * FROM {self.database}"
            rows = utilities.db_select(cur, query)
            for row in rows:
                print(row)

        return None

    def repo_details(self,username):
        """Fetch repository details for a user."""
        url = f"{self.BASE_URL}/users/{username}/repos"
        response = requests.get(url, headers=self.HEADERS)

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
                    count_languages = len(set(self.top_languages).intersection(glanguages))
            return total_stars, count_languages, total_forks
        else:
            print(f"Error fetching repositories for {username}: {response.status_code}")
            return 0,0,0
        
    def github_user_extraction(self,username):
        try:        
                url = f"{self.BASE_URL}/users/{username}`"
                print(url)
                time.sleep(2)
                response = requests.get(url, headers=self.HEADERS)
                if response.status_code == 200:
                    data = response.json()
                    stargazers, languages, forks = self.repo_details(username)
                    name, twitter_handle, email, followers, repos = data.get("name", "Not available"),data.get("twitter_username", "Not available"),data.get("email", "Not available"), data.get("followers", 0),data.get("public_repos", 0) 
                else:
                    print(f"API response Error fetching data for {username}: {response.status_code}")
                    name, twitter_handle, email, followers, repos,stargazers,languages,forks = "Error","Error","Error",0,0,0,0,0

        except Exception as e:
            print("Something wrong in the github_user_exctraction function :", e)

        finally:
            return [name,twitter_handle, email,followers, repos,stargazers,languages,forks]
    

    def git_data_into_db(self):       
        GUSERS = []         
        with utilities.cursor_handler(utilities.con) as cur:
            try:
                query = (f"SELECT USERID,STACKOVERFLOW_LINK FROM {self.database}")
                file_data = utilities.db_select(cur, query)
                print("Data from stack table in database: ")
                print(file_data)
                for each in file_data:
                    print(f'Getting GitHub link for user {each[0]}')
                    flag, git_lnk = self.extract_github_link(each[-1])
                    print(git_lnk)
                    if flag:
                        username = git_lnk[19:]
                        name,twitter_handle, email,followers, repos,stargazers,languages,forks = self.github_user_extraction(username)
                        print(each[0],username,name,twitter_handle, email,followers, repos,stargazers,languages,forks,git_lnk)
                        g = Github_user(each[0],username,name,twitter_handle, email,followers, repos,stargazers,languages,forks,git_lnk)
                        GUSERS.append(g)
                    else:
                        continue

            except Exception as e:
                print("Error in fetching stack data for the github data into db function ", e) 

            print("Number of git users: ", len(GUSERS))

            for g_user in GUSERS:
                try:
                    query = (f"SELECT USERID FROM {self.database} WHERE USERID = {each[0]}")
                    rows = utilities.db_select(cur, query)
                except:
                    rows=[]
                
                if len(rows)>0:
                    print(f'{g_user.userid} already exists in the table')
                else:
                    print(f"Inserting {g_user.userid} and {g_user.gitlnk} into {self.database} table")
                    query = f"INSERT INTO {self.database} VALUES ({g_user.userid}, '{g_user.username}', '{g_user.name}', '{g_user.twitter_handle}', '{g_user.email}', {g_user.followers}, {g_user.repos},{g_user.stars},{g_user.languages},{g_user.forks},'{g_user.gitlnk}')"
                    utilities.insert_db(cur, query)





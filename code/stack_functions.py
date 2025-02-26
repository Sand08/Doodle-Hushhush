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


#Accepting cookies
def accept_cookies(driver):
    try:
        cookie_button = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.ID, "onetrust-accept-btn-handler"))
    )
        cookie_button.click()
    except Exception as e:
        print("No cookie banner found.")


#Relevant tags for the roles
collective_tags = {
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
all_collective_tags = set(tag for tags in collective_tags.values() for tag in tags)



#Getting user details
def get_users(driver,page_num):
    users = driver.find_elements(By.CLASS_NAME,"user-details")
    for user in users:
        name_element = user.find_element(By.TAG_NAME, "a")
        link = name_element.get_attribute('href')
        name = name_element.text
        match = re.search(r"/users/(\d+)/", link)
        uid = int(match.group(1))
        print(name,link,uid)

        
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
                common_tags = all_collective_tags.intersection(set(tags))
                tags_count = len(common_tags)
                print("Common Tags Count:", len(common_tags))
            except:
                tags_count = 0

        else:
            print("API request failed with status code:", response.status_code)
        
        #Check if user already exists in the database
        with utilities.cursor_handler(utilities.con) as cur:
            print("Inside context")
            try:
                query = f"SELECT * FROM STACKOVERFLOW_USER WHERE USERID = {uid} AND PAGE_NUMBER = {page_num}"
                rows = utilities.db_select(cur, query)
            except:
                rows = []
            if len(rows) > 0:
                print("User already exists in the database")
                continue
            else:
                print("Inserting User")
                query = f"INSERT INTO STACKOVERFLOW_USER VALUES ({uid}, '{name}', {reputation}, {silver_badges}, {gold_badges}, {tags_count}, '{link}',{page_num})"
                utilities.insert_db(cur, query)

                                

        print(uid,name,reputation,silver_badges,gold_badges,tags_count,link)

        time.sleep(3)
        break
        
    return None

def view_users():
    with utilities.cursor_handler(utilities.con) as cur:
        query = "SELECT * FROM STACKOVERFLOW_USER"
        rows = utilities.db_select(cur, query)
        for row in rows:
            print(row)

    return None
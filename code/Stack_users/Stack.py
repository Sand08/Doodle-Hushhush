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
stack_overflow_tags = [
    # Programming Languages
    "python", "java", "csharp", "javascript", "typescript", "golang", "rust", "c", "c++", "ruby", "swift", "kotlin", 
    
    # Cloud & DevOps
    "aws", "azure", "gcp", "kubernetes", "docker", "terraform", "ansible", "devops", "serverless", "cloud-architecture", 

    # System Design & Architecture
    "microservices", "system-design", "event-driven", "distributed-systems", "scalability", "high-availability", 
    "load-balancing", "cloud-computing", "api-design", "monolith", "event-sourcing", "cqrs", 


    # Web Development & APIs
    "rest", "graphql", "api-gateway", "http", "websockets", "fastapi", "express", "flask", "spring-boot", "django",

    # Security
    "authentication", "authorization", "jwt", "oauth", "ssl", "tls", "https", "encryption", "firewalls", 

    # Performance & Optimization
    "performance", "profiling", "memory-leaks", "optimization", "concurrency", "multithreading", "parallel-processing", 


    # Infrastructure & Networking
    "networking", "dns", "proxy", "reverse-proxy", "nginx", "apache", "load-balancer", 


    # Software Development Principles
    "solid-principles", "design-patterns", "clean-code", "best-practices", "tdd", "bdd", "refactoring",

    # Other Relevant Topics
    "enterprise-architecture", "scalability", "legacy-code", "modernization", "cloud-migration", "observability",
]



#Getting user details
def get_users(driver):
    users = driver.find_elements(By.CLASS_NAME,"user-details")
    for user in users:
        user_details = []
        name_element = user.find_element(By.TAG_NAME, "a")
        link = name_element.get_attribute('href')
        name = name_element.text
        match = re.search(r"/users/(\d+)/", link)
        uid = int(match.group(1))
        print(name,link,uid)

        #Re
        api = f"https://api.stackexchange.com/2.3/users/{uid}?site=stackoverflow"
        print(api)
        time.sleep(10)
        response = requests.get(api)
        
        # Check if request is successful
        if response.status_code == 200:
            data = response.json()  # Convert response to JSON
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
                common_tags = set(stack_overflow_tags).intersection(set(tags))
                tags_count = len(common_tags)
                print("Common Tags Count:", len(common_tags))
            except:
                tags_count = 0
            # print(tags)
        else:
            print("API request failed with status code:", response.status_code)



        # print("Common Tags:", common_tags)


        #Getting github link
        # driver.execute_script("window.open(arguments[0]);", link)
        
        # driver.switch_to.window(driver.window_handles[-1])

        

        # try:
        #     gitlink = driver.find_element(By.XPATH, '//*[@id="mainbar-full"]/div[1]/div[1]/div/ul[2]/li[2]/a').get_attribute('href')
        #     print(gitlink)
        # except Exception as e:
        #     print(e)
        #     gitlink = 'Not Available'
        #print(f'"user_id":{uid},"user_name":{name},"reputation":{reputation},"silver_badges":{silver_badges},"gold_badges":{gold_badges},"tags":{tags_count}')

        #figure out how to update
        #user_details= [f'"user_id":{uid},"user_name":{name},"reputation":{reputation},"silver_badges":{silver_badges},"gold_badges":{gold_badges},"tags":{tags},github_link":{gitlink}']
        user_details.append([uid,name,reputation,silver_badges,gold_badges,tags_count,link])
        print(user_details)
        # print(len(user_details))
        write_to_csv(user_details)
        # driver.close()
        time.sleep(3)
        # if len(driver.window_handles) > 0:
        #     driver.switch_to.window(driver.window_handles[0])
        
    return None

def write_to_csv(user_details):
    # Save to CSV file
    csv_file = "user_details_sanstack.csv"

    file_exists = os.path.exists(csv_file)

    with open(csv_file, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        # Write headers only if the file does not exist
        if not file_exists:
            writer.writerow(["user_id", "user_name", "reputation", "silver_badges", "gold_badges", "tags", "stack_link"])

        # Write all user details to CSV
        writer.writerows(user_details)
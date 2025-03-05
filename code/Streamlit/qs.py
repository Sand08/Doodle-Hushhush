from selenium import webdriver

from selenium.webdriver.common.by import By

from selenium.webdriver.chrome.service import Service

from selenium.webdriver.support.ui import WebDriverWait

from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.chrome.options import Options

from bs4 import BeautifulSoup

import os

CHROMEDRIVER_PATH = "/Users/aikyask/Downloads/chromedriver-mac-arm64/chromedriver"

service = Service(CHROMEDRIVER_PATH)

driver = webdriver.Chrome(service=service)

def get_questions():

    driver = webdriver.Chrome(service=service)

    wait = WebDriverWait(driver, 10)

    url = "https://leetcode.com/discuss/interview-question/4632243/Leetcode-most-liked-questions-1-100"

    driver.get(url)

    try:

        wait.until(EC.element_to_be_clickable((By.ID, "onetrust-accept-btn-handler"))).click()

    except:

        pass

    questions = []

    try:

        wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="discuss-container"]/div/div/div/div[2]/div[1]/div[2]/div[2]/div/table/tbody/tr')))

        question_elements = driver.find_elements(By.XPATH, '//*[@id="discuss-container"]/div/div/div/div[2]/div[1]/div[2]/div[2]/div/table/tbody/tr')

        #print(len(question_elements))
        for row in question_elements:

            try:

                title_element = row.find_element(By.XPATH, './td[2]/a')

                title = title_element.text

                link = title_element.get_attribute("href")

                questions.append((title, link))
                print(title)
            except:

               continue
    
    except:
        print("Error")
    driver.quit()

    return questions

def get_problem_statement(problem_url):

    driver = webdriver.Chrome(service=service)

    wait = WebDriverWait(driver, 10)

    driver.get(problem_url)

 

    try:

        description_element = wait.until(EC.presence_of_element_located((By.XPATH, '//*[@data-track-load="description_content"]')))

        raw_html = description_element.get_attribute("innerHTML")

        soup = BeautifulSoup(raw_html, "html.parser")

        description_text = soup.get_text(separator="\n").strip()

    except:
        print("Unable to reach problem statement")
        raw_html, description_text = "", ""

    driver.quit()

    return raw_html, description_text

questions = get_questions()

print(len(questions))

folder_name = "/Users/aikyask/Desktop/bdp-oct24-exam-bdp_oct24_group2/code/AStackoverflow/UI/questionss"

for question in questions:
    
    title, link = question

    raw_html, description_text = get_problem_statement(link)

    print(title)

    file_path = os.path.join(folder_name, f"{title}.html")

    # Ensure the folder exists
    os.makedirs(folder_name, exist_ok=True)

    # Save the file
    with open(file_path, "w", encoding="utf-8") as file:
        file.write(raw_html)

    print(f"File saved at: {title}.html")




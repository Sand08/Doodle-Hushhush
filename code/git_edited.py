from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
import utilities
import sqlite3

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
                # Write the file
                with utilities.cursor_handler(utilities.con) as cur:
                    try:
                        query = (f"SELECT USERID FROM GITHUB_USER")
                        rows = utilities.db_select(cur, query)
                    except:
                        rows=[]
                    
                    if len(rows)>0:
                        print(f'{each[0]} already exists in the table')
                    else:
                        print(f"Inserting {each[0]} and {git_lnk} into GITHUB_USER table")
                        query = f"INSERT INTO GITHUB_USER(USERID,GITHUB_LINK) VALUES ({each[0]}, '{git_lnk}')"
                        utilities.insert_db(cur, query)
            else:
                continue

    except Exception as e:
        print("Error:", e)

view_users()

# Clean up and close the browser once done
driver.quit()


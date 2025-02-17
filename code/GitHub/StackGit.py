import csv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service

path = r"/Users/sandeepsharma/Downloads/chromedriver-mac-arm64/chromedriver"
# Set up the Selenium WebDriver
service = Service(path)

# options.add_argument("--headless")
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


def extract_github_link(profile_url):
    """
    Navigates to the given profile URL and returns the GitHub link found on the page.
    If the GitHub link cannot be found within 10 seconds, returns None.
    """
    driver.get(profile_url)
    try:
        # Wait up to 10 seconds for the GitHub link element to load.
        github_element = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(
                (By.XPATH, '//a[@rel="me" and contains(@href, "github.com")]')
            )
        )
        return github_element.get_attribute('href')
    except Exception as e:
        print(f"Error fetching GitHub link from {profile_url}: {e}")
        return None

# Define your input and output CSV file paths
input_csv = '/Users/sandeepsharma/Desktop/bdp-oct24-exam-bdp_oct24_group2/code/GitHub/Merged_Users.csv'   # CSV file containing profile URLs in a column named "url"
output_csv = 'output.csv' # CSV file where results will be written

with open(input_csv, 'r', newline='', encoding='utf-8') as infile, \
     open(output_csv, 'a', newline='', encoding='utf-8') as outfile:
    
    reader = csv.DictReader(infile)
    # Add a new field for the GitHub URL
    fieldnames = reader.fieldnames + ['github_url']
    writer = csv.DictWriter(outfile, fieldnames=fieldnames)
    
    # Process each row in the CSV
    for row in reader:
        profile_url = row['stack_link']
        github_url = extract_github_link(profile_url)
        row['github_url'] = github_url
        writer.writerow(row)
        print(f"Processed {profile_url}: GitHub URL = {github_url}")

# Clean up and close the browser once done
driver.quit()

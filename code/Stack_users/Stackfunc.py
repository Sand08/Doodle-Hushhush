from Stack import *


path = "/Users/sandeepsharma/Downloads/chromedriver-mac-arm64/chromedriver"
# Set up the Selenium WebDriver
service = Service(path)
options = Options()
# options.add_argument("--headless")
driver = webdriver.Chrome(service=service)

# URL to scrape
url = "https://stackoverflow.com/users?page=13&tab=reputation&filter=all"
driver.get(url)
time.sleep(5)
accept_cookies(driver)



#NEXT BUTTON NOT WORKING

#ALrady got until 1-4, new data from 6th need to be added
for i in range(13,16):
    if i>13:
    # Extract users from the first page
        print(f"Page {i} Users:")
        get_users(driver)
    else:
        print(f"Skiped {i}th page")

    next_button = driver.find_element(By.CSS_SELECTOR, "a.s-pagination--item.js-pagination-item[rel='next']")
    next_button.click()
# Close the driver
driver.quit()
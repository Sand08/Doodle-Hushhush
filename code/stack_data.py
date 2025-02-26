from stack_functions import *
path = "/Users/sandeepsharma/Downloads/chromedriver-mac-arm64/chromedriver"
# Set up the Selenium WebDriver
service = Service(path)
options = Options()
# options.add_argument("--headless")
driver = webdriver.Chrome(service=service)

# URL to scrape
url = "https://stackoverflow.com/users?page=1&tab=reputation&filter=all"
driver.get(url)
time.sleep(5)
accept_cookies(driver)



#NEXT BUTTON NOT WORKING

#ALrady got until 1-4, new data from 6th need to be added
for i in range(20):

# Extract users from the first page
    print(f"Page {i} Users:")
    pg_num = i
    get_users(driver,pg_num)


    next_button = driver.find_element(By.CSS_SELECTOR, "a.s-pagination--item.js-pagination-item[rel='next']")
    next_button.click()
    break

view_users()
# Close the driver
driver.quit()
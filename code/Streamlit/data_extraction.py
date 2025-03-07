from functions import *
from model_training import model_train
import utilities
def stack_scraping(Stack):
    Stack.driver.get(Stack.url)
    time.sleep(5)
    accept_cookies(Stack.driver)

    for i in range(20):
    # Extract users from the first page
        print(f"Page {i} Users:")
        pg_num = i
        Stack.get_stack_users(pg_num)
        next_button = Stack.driver.find_element(By.CSS_SELECTOR, "a.s-pagination--item.js-pagination-item[rel='next']")
        next_button.click()
    Stack.driver.quit()


def start_Scraping(sdatabase,gdatabase):
    Stack = Stackoverflow(sdatabase)
    stack_scraping(Stack)
    Stack.view_stack_users()

    #Getting github data
    Git = Github(gdatabase)
    Git.git_data_into_db()
    Git.driver.quit()
    Git.view_git_users


if __name__ == "__main__":
    start_Scraping("STACKOVERFLOW_USER","GITHUB_USER")
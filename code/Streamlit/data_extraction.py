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
        break
    Stack.driver.quit()

Stack = Stackoverflow()
stack_scraping(Stack)
Stack.view_stack_users()

#Getting github data
Git = Github()
Git.git_data_into_db()
Git.driver.quit()
Git.view_git_users

#Checking if new model needs to be trained
with utilities.cursor_handler(utilities.con) as cur:
    try:
        size = utilities.db_select(cur,"SELECT * TRAIN_GU")
        if len(size)>50000:
            model_train()
    except Exception as e:
        print("Error occured in trying to train model again, ",e)

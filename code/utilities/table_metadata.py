tableList = {
    "STACKOVERFLOW_USER": ["USERID","USERNAME","REPUTATION", "SILVER_BADGES","GOLD_BADGES","COLLECTIVE_TAGS","STACKOVERFLOW_LINK","PAGE_NUMBER"],
    "GITHUB_USER": ["USERID","USERNAME","NAME","TWITTER_HANDLE","EMAIL_ID","FOLLOWERS","REPOSITORIES","STARS","LANGUAGES","FORKS","GITHUB_LINK"],
    "CANDIDATE_CREDENTIALS": ["USERID","EMAIL_ID","USERNAME","PASSWORD"]
}

import sqlite3
import os
base_dir = os.path.dirname(os.path.abspath(__file__))
db_path= os.path.join(base_dir, "hushhush.db")
con = sqlite3.connect(db_path, check_same_thread=False)

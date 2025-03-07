import utilities
import pandas as pd

with utilities.cursor_handler(utilities.con) as cur:
        query = "DROP TABLE CANDIDATE_CREDENTIALS"
        cur.execute(query)
        print('DROPPED')
# df = pd.read_sql_query("SELECT * FROM CANDIDATE_CREDENTIALS", utilities.con)
# print(df.columns)
# df.loc[len(df)] = [123445,"manager@doodle.com","manager","manager@123","manager"]
# print(df.head(7))
# username = input("Enter username: ")
# password = input("Enter password: ")

# flag=False
# for i in range(len(df)):
#     if df["USERNAME"][i] == username and df["PASSWORD"][i] == password:
#         flag=True
#         role = df["role"][i]
#         break
# if flag:
#     print("Logged in Successfully with role", role)
# else:
#     print("Invalid Credentials")
    
# USERS = pd.read_sql_query("SELECT * FROM CANDIDATE_CREDENTIALS", utilities.con)
# USERS["FINAL_SUBMIT"] = False

# USERS.to_sql("CANDIDATE_CREDENTIALS", utilities.con, if_exists="replace", index=False)
# df = pd.read_sql_query("SELECT * FROM CANDIDATE_CREDENTIALS", utilities.con)
# print(df.head(7))
# # # import os
# import random

# questions = {}
# qlist = random.sample(os.listdir("code\Streamlit\questionss"),3)
# for i in range(1,len(qlist)+1):
#     questions[f"Questions {i}"] = qlist[i-1]

# print(q
# uestions)
# from datetime import datetime, timedelta
# print((datetime.now() - datetime.now()).days)
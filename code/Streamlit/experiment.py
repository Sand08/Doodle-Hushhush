import utilities
import pandas as pd

with utilities.cursor_handler(utilities.con) as cur:
        query = "DROP TABLE CANDIDATE_CREDENTIALS"
        cur.execute(query)
        print('DROPPED')

# with utilities.cursor_handler(utilities.con) as cur:
#     models = utilities.db_select(cur,"SELECT MODEL_BLOB FROM models")
#     print(models[0][0])
# import sqlite3
# import pickle
# from datetime import datetime

# # Read your saved model file
# with open("rf_model.pkl", "rb") as f:
#     model_binary = f.read()
   
# with utilities.cursor_handler(utilities.con) as cur:
#     accuracy = utilities.db_select(cur,"SELECT * FROM models")
#     print(accuracy)

#     query = "SELECT MODEL_BLOB FROM models" 
#     cur.execute(query)
#     model= cur.fetchall()[0][0]

# rf_mod = pickle.loads(model)

# ypred = rf_mod.predict(X_test)
# print(ypred)
# with utilities.cursor_handler(utilities.con) as cur:
#         query = "SELECT name FROM sqlite_master WHERE type='table';" 
#         cur.execute(query)
#         tables= cur.fetchall()
#         for tabke in tables:
#                 print(tabke[0])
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
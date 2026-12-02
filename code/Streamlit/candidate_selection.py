import os
import pickle
import utilities
import pandas as pd
import numpy as np


def shortlisting_candidates():
    #Using model from database
    with utilities.cursor_handler(utilities.con) as cur:
        models = utilities.db_select(cur,"SELECT MODEL_BLOB FROM models")
        rf_model = pickle.loads(models[0][0])
        print("Model Loaded")

    #Reading from the database
    print("Retrieving Data from Database..")
    s_df = pd.read_sql_query("SELECT * FROM STACKOVERFLOW_USER", utilities.con)
    g_df =  pd.read_sql_query("SELECT * FROM GITHUB_USER", utilities.con)

    #Combing the dataframes
    combined_df = pd.concat([s_df, g_df],axis= 1)

    #Dropping the columns that are not needed for model prediction
    df = combined_df.drop(['USERID', 'USERNAME','STACKOVERFLOW_LINK', 'PAGE_NUMBER', 'USERNAME', 'NAME', 'TWITTER_HANDLE', 'EMAIL_ID','GITHUB_LINK'],axis=1)
    candidates = np.asarray(df)

    #Selecting candidates using the trained model
    print("Predicting... ")
    predictions = rf_model.predict(candidates)

    #Adding the shortlisted column to the main data frame
    df['SHORTLISTED'] = predictions
    print("Shortlisting done")

    #Preparing the credentials database
    selected = df[df['SHORTLISTED']==1]
    print(len(selected))
    # Get missing columns from df
    missing_columns = [col for col in combined_df.columns if col not in selected.columns]
    selected_candidates = selected.join(combined_df[missing_columns], how="left")

    #print(selected_candidates.columns)
    # Demo mode: invitations go to test inboxes set in TEST_EMAILS (comma-separated), not to the real candidates
    test_emails = [e.strip() for e in os.getenv("TEST_EMAILS", "").split(",") if e.strip()]
    selected_candidates['test_email_id'] = (test_emails * len(selected_candidates))[:len(selected_candidates)] if test_emails else None
    #Preparing credentials for these candidates
    with utilities.cursor_handler(utilities.con) as cur:
        for i in range(len(selected_candidates)):
            userid = selected_candidates.iloc[i][10]
            username = selected_candidates.iloc[i][12]
            email_id = selected_candidates.iloc[i][-1]
            password = (selected_candidates.iloc[i][12] +'@'+ '123').replace(' ','')
            final_submit = False
            invite = None
            query = f'INSERT INTO CANDIDATE_CREDENTIALS VALUES ({userid},"{email_id}","{username}","{password}","candidate",{final_submit},NULL,"Not updated")'
            utilities.insert_db(cur,query)
            print(f'Inserted {email_id} into the database')
    print("DATABASE UPDATED")
    
shortlisting_candidates()
import pandas as pd
import utilities
import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix
from datetime import datetime
import pickle
import sqlite3

def model_train():
    try:
        #Reading the data from the database
        s_df = pd.read_sql_query("SELECT * FROM TRAIN_SU", utilities.con)
        g_df = pd.read_sql_query("SELECT * FROM TRAIN_GU", utilities.con)

        #Concatenating the dataframes to form a comon dataframe
        combined_df = pd.concat([s_df, g_df],axis= 1)

        #Dropping unwanted columns
        df = combined_df.drop(['USERID', 'USERNAME','STACKOVERFLOW_LINK', 'PAGE_NUMBER', 'USERNAME', 'NAME', 'TWITTER_HANDLE', 'EMAIL_ID','GITHUB_LINK'],axis=1)

        #Clustering 
        X = np.asarray(df)

        # Apply K-Means clustering
        kmeans = KMeans(n_clusters=2)
        y_kmeans = kmeans.fit_predict(X)
        sil_score = silhouette_score(df, y_kmeans)
        print("K-Means clustering in completed")


        #Labelling the data
        df['CLUSTER'] = y_kmeans

        #Random Forest training
        #Spliting data into train and test
        X = df.drop(columns=['CLUSTER']) 
        y = df['CLUSTER']  
        
        # Train-test split

        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
        
        # print("Training Features Shape:", X_train.shape)
        # print("Testing Features Shape:", X_test.shape)
        # print("Training Target Shape:", y_train.shape)
        # print("Testing Target Shape:", y_test.shape)


        # Initialize and train the Random Forest Classifier
        rf_clf = RandomForestClassifier(n_estimators=100, random_state=42) 
        rf_clf.fit(X_train, y_train) # Predictions and Evaluation
        y_pred_rf = rf_clf.predict(X_test) # Evaluation Metrics
        print("Random Forest Classifier is Done")
        # print("Accuracy:", accuracy_score(y_test, y_pred_rf))
        # print("Precision:", precision_score(y_test, y_pred_rf))
        # print("Recall:", recall_score(y_test, y_pred_rf))
        # print("F1 Score:", f1_score(y_test, y_pred_rf))

        #Confusion matrix
        cm = confusion_matrix(y_test, y_pred_rf)
        # print("Confusion matrix: ",cm)

        #Pickling the model
        model_binary = pickle.dumps(rf_clf)
        date = datetime.now()
        month = date.month
        year = date.year
        MODEL_NAME = f"rf_model_{month}_{year}"
        try:
            with utilities.cursor_handler(utilities.con) as cur:
                rows= utilities.db_select(cur,"SELECT ACCURACY FROM models")
                if len(rows)<1:
                    existing_acc = 0
                else:
                    existing_acc = rows[0][0]
            print(existing_acc)
            if accuracy_score(y_test, y_pred_rf)>existing_acc:
                with utilities.cursor_handler(utilities.con) as cur:
                    cur.execute("INSERT INTO models (MODEL_NAME,MODEL_BLOB,ACCURACY,PRECISION,RECALL,F1_SCORE,TN,FP,FN,TP,DATE) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",(MODEL_NAME, model_binary,accuracy_score(y_test, y_pred_rf), precision_score(y_test, y_pred_rf), recall_score(y_test, y_pred_rf), f1_score(y_test, y_pred_rf), cm[0][0], cm[0][1], cm[1][0], cm[1][1], datetime.now()))
                    print("model inserted")
            else:
                print("Existing model is better or equally good")
        except sqlite3.OperationalError as error:
            if "no such table" in str(error):
                print("No such table exists, please create the model first")
        return "Model trained"
        
    except Exception as e:
        return f"Model failed to train: Error: {e}"
    
if __name__ == "__main__":
    model_train()
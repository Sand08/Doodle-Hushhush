import pickle

#Loaing my random forest model
with open("random_forest_model.pkl", "rb") as f:
    rf_model = pickle.load(f)

from model_training import model_train
from data_extraction import start_Scraping
from functions import *

choice = int(input("Please enter your choice as per what you wish to perform:\n1.Updation of available candidates\n2.Updation of model\n"))


if choice == 1:
    sdatabase = "STACKOVERFLOW_USER"
    gdatabase = "GITHUB_USER"
    start_Scraping(sdatabase,gdatabase)
    print("New Candidates have been added to the database")
else:
    sdatabase = "TRAIN_SU"
    gdatabase = "TRAIN_GU"
    start_Scraping(sdatabase,gdatabase)
    print("New Candidates have been added to the database")
    model_train()
    print("Model has been updated")
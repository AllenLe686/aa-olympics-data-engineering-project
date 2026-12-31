import pandas as pd

#Reads in the raw files
athlete_bio = pd.read_csv('data/raw/Olympic_Athlete_Biography.csv')
athlete_events = pd.read_csv('data/raw/Olympic_Athlete_Event_Details.csv')
country_profiles = pd.read_csv('data/raw/Olympic_Country_Profiles.csv')
event_results = pd.read_csv('data/raw/Olympic_Event_Results.csv')

#test
print("Test")


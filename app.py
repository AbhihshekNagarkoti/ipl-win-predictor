import streamlit as st
import pickle
import pandas as pd

pipe = pickle.load(open("pipe.pkl", "rb"))

st.title("IPL Win Predictor")

teams = [
    "Chennai Super Kings","Mumbai Indians","Royal Challengers Bengaluru",
    "Kolkata Knight Riders","Delhi Capitals","Rajasthan Royals",
    "Sunrisers Hyderabad","Punjab Kings","Gujarat Titans","Lucknow Super Giants"
]

cities = [
    'Navi Mumbai','Jaipur','Mumbai','Kolkata','Ranchi','Delhi','Ahmedabad',
    'Abu Dhabi','Hyderabad','Pune','Chandigarh','Raipur','Bengaluru',
    'Chennai','Bangalore','Unknown','Dharamsala','Lucknow','Dubai',
    'Port Elizabeth','Rajkot','Centurion','Durban','Sharjah',
    'Visakhapatnam','Mohali','Johannesburg','New Chandigarh','Guwahati',
    'Kochi','Kimberley','Cape Town','Nagpur','Cuttack','Indore','Kanpur',
    'East London','Bloemfontein'
]

col1, col2 = st.columns(2)
with col1:
    batting_team = st.selectbox("Batting Team", teams)
with col2:
    bowling_team = st.selectbox("Bowling Team", teams)

city = st.selectbox("Host City", cities)

runs_target = st.number_input("Target Runs", min_value=1)

col3, col4, col5 = st.columns(3)
with col3:
    score = st.number_input("Current Score", min_value=0)
with col4:
    overs = st.number_input("Overs Completed", min_value=0.1, max_value=20.0)
with col5:
    wickets = st.number_input("Wickets Fallen", min_value=0, max_value=10)

if st.button("Predict Probability"):

    runs_left = runs_target - score
    balls_left = 120 - int(overs * 6)
    wickets_left = 10 - wickets

    if runs_left < 0:
        st.success("Batting team has already won 🎉")

    elif balls_left <= 0:
        st.error("No balls left!")

    else:
        crr = score / overs
        rrr = (runs_left * 6) / balls_left
        runs_target

        input_df = pd.DataFrame({
            "batting_team": [batting_team],
            "bowling_team": [bowling_team],
            "city": [city],
            "runs_left": [runs_left],
            "balls_left": [balls_left],
            "wickets_left": [wickets_left],
            "CRR": [crr],
            "RRR": [rrr],
            "runs_target":[runs_target]
        })

        win_prob = pipe.predict_proba(input_df)
        loss = win_prob[0][0]
        win = win_prob[0][1]
        st.text((batting_team) + "-"+ str(round(win*100))) 
        st.text((bowling_team) + "-"+ str(round(loss*100))) 
        
        

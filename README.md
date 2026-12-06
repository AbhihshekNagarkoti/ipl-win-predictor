# IPL Win Predictor

Predicts the batting team's win probability during an IPL chase.

- **Model:** scikit-learn pipeline (one-hot encoding of teams and city + logistic regression), 76.4% test accuracy.
- **Inputs:** batting and bowling team, city, target, current score, overs completed, wickets fallen.
- **App:** Streamlit (`app.py`). The trained pipeline is in `pipe.pkl`.

## Run locally
```
pip install -r requirements.txt
streamlit run app.py
```

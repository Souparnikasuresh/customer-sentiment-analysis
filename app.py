
import pandas as pd
import nltk
import streamlit as st
import matplotlib.pyplot as plt

from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# ----------------------------------------
# PAGE CONFIG
# ----------------------------------------
st.set_page_config(
    page_title="Customer Sentiment Analysis",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Customer Sentiment Analysis")

# ----------------------------------------
# DOWNLOAD STOPWORDS
# ----------------------------------------
try:
    stopwords.words("english")
except LookupError:
    nltk.download("stopwords")

# ----------------------------------------
# CSV FILE UPLOAD
# ----------------------------------------
st.subheader("📂 Upload Customer Review CSV File")
uploaded_file = st.file_uploader("Upload CSV", type=["csv"])

if uploaded_file is None:
    st.info("⬆ Please upload a CSV file to continue")
    st.stop()

# ----------------------------------------
# LOAD DATA
# ----------------------------------------
@st.cache_data
def load_data(file):
    data = pd.read_csv(file)
    data.columns = data.columns.str.strip().str.lower()
    return data

data = load_data(uploaded_file)

st.success("✅ File uploaded successfully")
st.write("### Preview of Dataset")
st.dataframe(data.head())

# ----------------------------------------
# AUTO-DETECT COLUMNS
# ----------------------------------------
if "message" in data.columns:
    text_col = "message"
elif "review" in data.columns:
    text_col = "review"
elif "text" in data.columns:
    text_col = "text"
else:
    st.error("❌ No text column found (message / review / text)")
    st.stop()

if "sentiment" in data.columns:
    label_col = "sentiment"
elif "label" in data.columns:
    label_col = "label"
else:
    st.error("❌ No sentiment/label column found")
    st.stop()

X = data[text_col].astype(str)
y = data[label_col].astype(str)

# ----------------------------------------
# MODEL TRAINING
# ----------------------------------------
@st.cache_resource
def train_model(X, y):
    vectorizer = TfidfVectorizer(stop_words="english")
    X_vec = vectorizer.fit_transform(X)

    X_train, X_test, y_train, y_test = train_test_split(
        X_vec, y, test_size=0.2, random_state=42
    )

    model = MultinomialNB()
    model.fit(X_train, y_train)

    accuracy = accuracy_score(y_test, model.predict(X_test))
    return model, vectorizer, accuracy, X_test, y_test

model, vectorizer, accuracy, X_test, y_test = train_model(X, y)

# ----------------------------------------
# USER INPUT FOR SENTIMENT CHECK
# ----------------------------------------
st.subheader("📝 Enter a Review to Analyze")
user_input = st.text_area("Type customer review here")

if st.button("Analyze Sentiment"):
    if user_input.strip() == "":
        st.warning("⚠ Please enter a review")
    else:
        text_vector = vectorizer.transform([user_input])
        result = model.predict(text_vector)[0].lower()

        if result == "positive":
            st.success("😊 Positive Sentiment")
        elif result == "negative":
            st.error("😡 Negative Sentiment")
        else:
            st.info("😐 Neutral Sentiment")

# ----------------------------------------
# MODEL ACCURACY
# ----------------------------------------
st.subheader("🎯 Model Accuracy")
st.success(f"{accuracy * 100:.2f}%")

# ----------------------------------------
# SENTIMENT DISTRIBUTION GRAPH
# ----------------------------------------
st.subheader("📊 Dataset Sentiment Distribution")
sentiment_counts = data[label_col].value_counts()

fig1, ax1 = plt.subplots()
ax1.bar(sentiment_counts.index, sentiment_counts.values)
ax1.set_xlabel("Sentiment")
ax1.set_ylabel("Count")
ax1.set_title("Sentiment Distribution")
st.pyplot(fig1)

# ----------------------------------------
# PREDICTION PERCENTAGE GRAPH
# ----------------------------------------
st.subheader("📈 Prediction Percentage")
y_pred = model.predict(X_test)
pred_df = pd.Series(y_pred).value_counts(normalize=True) * 100

fig2, ax2 = plt.subplots()
ax2.bar(pred_df.index, pred_df.values)
ax2.set_ylabel("Percentage (%)")
ax2.set_title("Prediction Percentage")
st.pyplot(fig2)

# ----------------------------------------
# FOOTER
# ----------------------------------------
st.markdown("---")
st.caption("Customer Sentiment Analysis | Streamlit + Machine Learning")
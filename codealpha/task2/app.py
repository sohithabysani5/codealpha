import pandas as pd
import nltk
import streamlit as st
import string

from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Download NLTK data
nltk.download('punkt')
nltk.download('stopwords')

# Load FAQ data
faq = pd.read_csv('faq.csv')

# Text preprocessing function
def preprocess(text):
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    words = word_tokenize(text)

    stop_words = set(stopwords.words('english'))
    words = [word for word in words if word not in stop_words]

    return " ".join(words)

# Preprocess questions
faq['Processed'] = faq['Question'].apply(preprocess)

# TF-IDF vectorizer
vectorizer = TfidfVectorizer()
faq_vectors = vectorizer.fit_transform(faq['Processed'])

# Streamlit UI
st.title("FAQ Chatbot")

user_input = st.text_input("Ask your question:")

if user_input:
    processed_input = preprocess(user_input)

    input_vector = vectorizer.transform([processed_input])

    similarity = cosine_similarity(input_vector, faq_vectors)

    best_match = similarity.argmax()

    answer = faq.iloc[best_match]['Answer']

    st.write("Chatbot:", answer)
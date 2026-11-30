
import streamlit as st
import joblib
import re
from huggingface_hub import hf_hub_download

st.set_page_config(page_title="Research Signal Desk")

@st.cache_resource
def load_model():
    path = hf_hub_download(
        repo_id="harshvisangoi/research-signal-desk-model",
        filename="baseline.joblib"
    )
    return joblib.load(path)

model = load_model()

st.title("Research Signal Desk")
st.write("AI-powered research abstract classification")

text = st.text_area(
    "Enter a research paper abstract",
    height=250
)

if st.button("Classify"):
    text = re.sub(r'https?://\S+|\S+@\S+', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()

    if not text:
        st.warning("Please enter an abstract.")
    else:
        probabilities = model.predict_proba([text])[0]

        names = ['cs.AI', 'cs.LG', 'cs.CV', 'cs.CL']
        top = sorted(
            zip(names, probabilities),
            key=lambda x: x[1],
            reverse=True
        )[:3]

        st.success(f"Prediction: {top[0][0]}")

        st.subheader("Top 3 Predictions")

        for label, score in top:
            st.write(f"{label}: {score:.2%}")
            st.progress(float(score))

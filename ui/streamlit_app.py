import streamlit as st
import requests

st.title("Enterprise Document Intelligence")

query = st.text_input("Ask a question")

if st.button("Submit"):

    response = requests.get(
        "http://localhost:8000/chat",
        params={"query": query}
    )

    data = response.json()

    if "answer" in data:
        st.success(data["answer"])
    else:
        st.error(data)
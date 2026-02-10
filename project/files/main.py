import streamlit as st
import dotenv
import langchain
from langchain_google_genai import GoogleGenerativeAI 
from dotenv import load_dotenv
load_dotenv()
import os
os.environ["GOOGLE_API_KEY"]=os.getenv("gemini")


st.title("simple gemini model as a regular model")
prompt=st.text_area("type any query")

if st.button("give answer"):
    rmodel=GoogleGenerativeAI(model="gemini-2.5-flash-lite")
    response=rmodel.invoke(prompt)
    st.write(response)
    
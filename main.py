import streamlit as st
# from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
from langchain_google_genai import GoogleGenerativeAI
from langchain.chains import SimpleSequentialChain, SequentialChain
import os
from dotenv import load_dotenv
load_dotenv()

st.title("Travel Itinerary Planner")
st.sidebar.header("Trip Preferences")

destination = st.sidebar.text_input("Destination", "Paris")
days = st.sidebar.number_input("Number of Days", min_value=1, max_value=30, value=5)
interests = st.sidebar.multiselect("Interests",["Culture", "Adventure", "Food", "Nature", "Shopping","Relaxation"], default=["Culture", "Food"])

if st.sidebar.button("Generate Itinerary"):
    llm = GoogleGenerativeAI(model="gemini-1.5-flash", google_api_key=os.environ["GEMINI_API_KEY"])
    prompt = PromptTemplate(
        input_variables=["destination", "days", "interests"],
        template=("Create a {days}-day travel itinerary for {destination} focusing on {interests}."
        "Include daily activities, places to visit, and local food recommendations.")
    )

    itinerary = llm.invoke(prompt.format(destination=destination, days=days, interests=", ".join(interests)))
    st.subheader("Your Itinerary")
    st.write(itinerary)
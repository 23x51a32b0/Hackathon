import streamlit as st
from groq import Groq
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

st.set_page_config(page_title="StyleSense", page_icon="👗", layout="wide")

st.title("👗 StyleSense")
st.subheader("Generative AI–Powered Fashion Recommendation System")

st.markdown("Get personalized outfit recommendations powered by LLaMA 3.3 Versatile 🚀")

# Sidebar inputs
st.sidebar.header("👤 User Preferences")

gender = st.sidebar.selectbox("Gender", ["Female", "Male", "Other"])
age_group = st.sidebar.selectbox("Age Group", ["Teen", "20-30", "30-40", "40+"])
occasion = st.sidebar.selectbox("Occasion", ["Casual", "Party", "Wedding", "Office", "Festival"])
season = st.sidebar.selectbox("Season", ["Summer", "Winter", "Rainy", "Spring"])
color_preference = st.sidebar.text_input("Preferred Colors")
budget = st.sidebar.selectbox("Budget", ["Low", "Medium", "High"])

if st.button("✨ Generate Recommendation"):

    with st.spinner("Generating stylish recommendations..."):

        prompt = f"""
        You are a professional fashion stylist.
        Suggest a complete outfit based on:

        Gender: {gender}
        Age Group: {age_group}
        Occasion: {occasion}
        Season: {season}
        Preferred Colors: {color_preference}
        Budget: {budget}

        Provide:
        - Top wear
        - Bottom wear
        - Footwear
        - Accessories
        - Styling tips
        """

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are an expert fashion stylist."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=800
        )

        result = response.choices[0].message.content

        st.success("Here’s your personalized style recommendation 💃")
        st.markdown(result)

st.markdown("---")
st.caption("Powered by Groq LLaMA 3.3 | Built with Streamlit")

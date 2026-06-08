import google.generativeai as genai
import streamlit as st
genai.configure(api_key="API key")
model=genai.GenerativeModel("gemini-2.5-flash")
prompt=st.text_input("SMART EMAIL WRITER 📩📩")
uh =("You are a Smart Email Writer.You should write or reply to emails.Key features include Tome adjustment and quick reply.   ")
if st.button("submit"):
    response = model.generate_content(prompt+uh)
    st.write(response.text)




# py -m pip install streamlit
#py -m pip install google generativeai

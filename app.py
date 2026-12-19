import streamlit as st
import groq as Groq
st.set_page config(page_title = "myap_llm" , layout = "centered")
st.title("AI interview assistant")
st.caption("launched by nikhil")
st.caption("This application produces questions and answers for the a interviewers")
role = st.selectbox("job roll",["python Developer","ml developer","data analyst","sofware engineer","devops engineer","network engineer")

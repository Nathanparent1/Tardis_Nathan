import streamlit as st

#text
st.image("logo.jpg")
st.header("Welcome to Tardis!")
st.subheader("<Predict the unpredictable\>")
st.text("Welcome to the project Tardis that consists of improving the efficiency of train travel across the country. With this project you will be able to analyze historical train delay data, discover patterns, and try our predictive model able to forecast delays before they happen.")

st.markdown("---")

#information
st.session_state.user = ""
user_name = st.text_input("What is your name ?")
if user_name:
    st.write(f"Hi {user_name}! I hope you will enjoy this dashboard !")
st.session_state.user = user_name
age = st.slider("How old are you?", 0, 100, 25)
st.write("I'm ", age, "years old")

st.markdown("---")

option = st.multiselect("Are you hyped by this project ?", ("Obviously !", "For sure !", "Why not ?"))


st.write ("What do you want to see the most ?")
key_data = st.checkbox("Key data")
if key_data:
     st.write("There is big numbers in it !")
analyzes = st.checkbox("Analyzes")
if analyzes: 
     st.write("You will discover the informations Adam has for you !")
predictive_model = st.checkbox("Predictive model")
if predictive_model:
     st.write("Then, you will discover Tanys's super model!")

# end
st.text("Now that we know a bit more about you, you can choose the page you want to visit on the sidebar or click on the buttons just under this text")
if st.button("Go to key data ->"):
    st.switch_page("views/1_Key_data.py")
if st.button("Go to Analyzes ->"):
    st.switch_page("views/Analyzes.py")
if st.button("Go to Predictive model ->"):
    st.switch_page("views/Predictive_Model.py")
if st.button("Go to Chatbot ->"):
    st.switch_page("views/chatbot.py")
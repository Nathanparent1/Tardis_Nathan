import streamlit as st

st.set_page_config(
    page_title = "Tardis"
)

st.sidebar.success("select a page above")

st.sidebar.markdown("---")

st.sidebar.subheader("Contact us :")

with st.sidebar.form("Contact Form"):
    email = st.text_input("Email:")
    feedback = st.text_input("Feedback:")
    rate = st.slider("How many stars ?", 0, 5, 5)
    submit = st.form_submit_button("Submit")
if submit:
    if not email or not feedback:
        st.sidebar.error("Please fill all informations")
    else :
        st.sidebar.success("Feedback Successfully sent!")

st.sidebar.markdown("---")

st.sidebar.subheader("Made by:")
st.sidebar.text(" -Tanys Tassart\n -Adam El Manani\n -Nathan Parent")
st.logo("logo.jpg", size='large')


Homepage_page = st.Page("views/homepage.py", title="Homepage")
key_data_page = st.Page("views/1_Key_data.py", title="Key Data")
analyzes_page = st.Page("views/Analyzes.py", title="Analyzes")
Predictive_model_page = st.Page("views/Predictive_Model.py", title="Predictive model")
chatbot_page = st.Page("views/chatbot.py", title="Chatbot")

pg = st.navigation({
    "Home": [Homepage_page],
    "Informations": [key_data_page, analyzes_page, Predictive_model_page, chatbot_page]
})

pg.run()

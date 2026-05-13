import streamlit as st

# Page Config
st.set_page_config(
    page_title="Login Page",
    page_icon="🔐",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>
.main {
    background-color: #f4f4f4;
}

.login-box {
    background: white;
    padding: 30px;
    border-radius: 15px;
    box-shadow: 0px 0px 10px rgba(0,0,0,0.1);
}

.stButton button {
    width: 100%;
    background-color: #4CAF50;
    color: white;
    border-radius: 8px;
    height: 45px;
    font-size: 16px;
}

.stTextInput input {
    border-radius: 8px;
}
</style>
""", unsafe_allow_html=True)

# Title
st.title("🔐 Login Page")

# Login Form
with st.container():
    st.markdown('<div class="login-box">', unsafe_allow_html=True)

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    login_btn = st.button("Login")

    if login_btn:
        if username == "admin" and password == "1234":
            st.success("Login Successful ✅")
        else:
            st.error("Invalid Username or Password ❌")

    st.markdown('</div>', unsafe_allow_html=True)

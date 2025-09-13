import streamlit as st
from pymongo import MongoClient

# MongoDB Setup
client = MongoClient("mongodb://localhost:27017/")
db = client["voting_db"]
users_col = db["users"]
votes_col = db["votes"]

# Session State
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "email" not in st.session_state:
    st.session_state.email = ""

# Page setup
st.set_page_config(page_title="Voting App", layout="centered")

# CSS
st.markdown("""
    <style>
        body {
            background: linear-gradient(to right, #4facfe, #00f2fe);
            color: white;
        }
        .main {
            background: rgba(255, 255, 255, 0.1);
            padding: 30px;
            border-radius: 15px;
            text-align: center;
            color: white;
            max-width: 700px;
            margin: auto;
        }
        .block-container {
            padding-top: 2rem;
        }
        .vote-btn {
            background-color: #ffcc00;
            color: black;
            padding: 12px 24px;
            font-size: 18px;
            border: none;
            border-radius: 5px;
            font-weight: bold;
            transition: 0.3s ease-in-out;
            box-shadow: 0px 4px 8px rgba(0, 0, 0, 0.2);
        }
        .vote-btn:hover {
            background-color: #ff9900;
        }
        .voted-msg {
            font-size: 20px;
            color: yellow;
        }
    </style>
""", unsafe_allow_html=True)

# Helper functions
def login_user(email, password):
    return users_col.find_one({"email": email, "password": password})

def has_already_voted(email):
    return votes_col.find_one({"email": email}) is not None

def record_vote(email, category):
    if not has_already_voted(email):
        votes_col.insert_one({"email": email, "category": category})
        return True
    return False

# App Logic
st.markdown("<div class='main'>", unsafe_allow_html=True)

if not st.session_state.logged_in:
    st.markdown("### 🗳️ Login to Vote")
    with st.form("login_form"):
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Login")
        if submitted:
            user = login_user(email, password)
            if user:
                st.session_state.logged_in = True
                st.session_state.email = email
                st.success("Login successful!")
                st.rerun()
            else:
                st.error("Invalid credentials")

elif st.session_state.logged_in:
    email = st.session_state.email
    if has_already_voted(email):
        st.markdown("<p class='voted-msg'>✅ You have already voted. Thank you!</p>", unsafe_allow_html=True)
    else:
        st.markdown("### 🗳️ Cast Your Vote")
        options = ["BJP", "CONGRESS", "BRS", "TDP"]
        choice = st.radio("Select your party:", options)
        if st.button("Submit Vote", key="submit_vote", help="Click to cast your vote"):
            success = record_vote(email, choice)
            if success:
                st.success("🎉 Vote submitted successfully!")
                st.rerun()
            else:
                st.error("❌ You have already voted.")

    if st.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.email = ""
        st.rerun()

st.markdown("</div>", unsafe_allow_html=True)

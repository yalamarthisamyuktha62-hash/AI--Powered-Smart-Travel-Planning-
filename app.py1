import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="AI Smart Travel Planner",
    page_icon="✈️",
    layout="wide"
)

# Application Title
st.title("✈️ AI-Powered Smart Travel Planner")

st.write(
    "Welcome to your intelligent travel planning assistant! "
    "Plan your trips with personalized travel recommendations."
)

st.divider()

# Travel Details
st.header("🌍 Plan Your Trip")

col1, col2 = st.columns(2)

with col1:
    destination = st.text_input(
        "📍 Enter Your Destination",
        placeholder="Example: Hyderabad"
    )

    travel_days = st.number_input(
        "📅 Number of Travel Days",
        min_value=1,
        max_value=30,
        value=3
    )

with col2:
    budget = st.number_input(
        "💰 Your Budget (₹)",
        min_value=1000,
        value=10000
    )

    travel_type = st.selectbox(
        "👨‍👩‍👧 Travel Type",
        ["Solo", "Family", "Friends", "Couple", "Business"]
    )

# Generate Travel Plan
if st.button("✈️ Generate Travel Plan"):

    if destination.strip():

        st.success("Your travel details have been submitted!")

        st.subheader("🌍 Your Travel Details")

        st.write("**Destination:**", destination)
        st.write("**Travel Days:**", travel_days)
        st.write("**Budget:** ₹", budget)
        st.write("**Travel Type:**", travel_type)

        st.info(
            "AI-powered travel recommendations "
            "will be added in the next development stage."
        )

    else:
        st.warning("Please enter your destination!")

st.divider()

# Footer
st.markdown("""
### ✨ Explore the World with AI

Developed using Python and Streamlit.

**AI-Powered Smart Travel Planning**
""")

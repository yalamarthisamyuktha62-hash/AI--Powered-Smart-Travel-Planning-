import os
import requests
import streamlit as st
from datetime import date

from travel_planner import generate_travel_plan
from ai_recommendation import get_travel_recommendations
from places import get_tourist_places
from weather import get_weather


# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="AI Smart Travel Planner",
    page_icon="✈️",
    layout="wide"
)


# --------------------------------
# CUSTOM DESIGN
# --------------------------------

st.markdown("""
<style>
.stApp {
    background-color: #f0f5fa;
}

.main-title {
    text-align: center;
    color: #123456;
    font-size: 38px;
    font-weight: bold;
}

.subtitle {
    text-align: center;
    color: #555555;
    font-size: 18px;
}

.stButton button {
    background-color: #1565c0;
    color: white;
    border-radius: 10px;
    width: 100%;
    height: 45px;
}
</style>
""", unsafe_allow_html=True)


# --------------------------------
# APPLICATION TITLE
# --------------------------------

st.markdown(
    '<div class="main-title">✈️ AI-Powered Smart Travel Planner</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Plan Smarter | Travel Better | Explore More</div>',
    unsafe_allow_html=True
)

st.divider()


# --------------------------------
# IBM GRANITE INTEGRATION
# --------------------------------

def generate_with_granite(prompt):

    api_key = os.getenv("WATSONX_API_KEY")
    project_id = os.getenv("WATSONX_PROJECT_ID")
    url = os.getenv(
        "WATSONX_URL",
        "https://us-south.ml.cloud.ibm.com"
    )

    model_id = os.getenv(
        "WATSONX_MODEL_ID",
        "ibm/granite-3-8b-instruct"
    )

    if not api_key or not project_id:
        return None

    try:

        token_response = requests.post(
            "https://iam.cloud.ibm.com/identity/token",
            headers={
                "Content-Type": "application/x-www-form-urlencoded"
            },
            data={
                "grant_type": "urn:ibm:params:oauth:grant-type:apikey",
                "apikey": api_key
            },
            timeout=30
        )

        token_response.raise_for_status()

        token = token_response.json()["access_token"]

        response = requests.post(
            f"{url}/ml/v1/text/generation?version=2024-05-31",
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json"
            },
            json={
                "model_id": model_id,
                "project_id": project_id,
                "input": prompt,
                "parameters": {
                    "max_new_tokens": 1200,
                    "temperature": 0.5
                }
            },
            timeout=90
        )

        response.raise_for_status()

        result = response.json()

        return result["results"][0]["generated_text"]

    except Exception as error:
        st.warning(f"IBM Granite connection issue: {error}")
        return None


# --------------------------------
# TRAVEL INPUT FORM
# --------------------------------

st.header("🌍 Plan Your Trip")

col1, col2 = st.columns(2)

with col1:

    source = st.text_input(
        "Starting Location",
        placeholder="Example: Hyderabad"
    )

    destination = st.text_input(
        "Destination",
        placeholder="Example: Goa"
    )

    travel_date = st.date_input(
        "Travel Date",
        min_value=date.today()
    )

    days = st.number_input(
        "Number of Days",
        min_value=1,
        max_value=30,
        value=3
    )

with col2:

    budget = st.number_input(
        "Total Budget (₹)",
        min_value=1000,
        value=15000,
        step=1000
    )

    travelers = st.number_input(
        "Number of Travelers",
        min_value=1,
        max_value=20,
        value=2
    )

    travel_type = st.selectbox(
        "Travel Type",
        ["Solo", "Family", "Friends", "Couple", "Business"]
    )

    transport = st.selectbox(
        "Transportation Preference",
        ["Bus", "Car", "Bike", "Any"]
    )


# --------------------------------
# ADDITIONAL PREFERENCES
# --------------------------------

st.subheader("🎯 Your Preferences")

preferences = st.multiselect(
    "Select Your Interests",
    [
        "Adventure",
        "Nature",
        "Beaches",
        "Historical Places",
        "Shopping",
        "Food",
        "Temples",
        "Photography"
    ]
)

special_requests = st.text_area(
    "Additional Requirements",
    placeholder="Enter your travel preferences..."
)


# --------------------------------
# TRANSPORTATION INFORMATION
# --------------------------------

transport_details = {

    "Bus": "Budget-friendly bus travel. Check routes and schedules with operators.",

    "Car": "Private car travel with flexible stops and route planning.",

    "Bike": "Two-wheeler travel suitable for flexible short-distance exploration.",

    "Any": "Compare bus, car and bike based on distance, cost and convenience."

}


# --------------------------------
# GENERATE TRAVEL PLAN
# --------------------------------

if st.button("✨ Generate My Travel Plan"):

    if not source.strip() or not destination.strip():

        st.error("Please enter both starting location and destination.")

    elif budget <= 0:

        st.error("Please enter a valid budget.")

    else:

        with st.spinner("🤖 AI Travel Planner is preparing your trip..."):

            try:

                # Travel budget calculation

                plan = generate_travel_plan(
                    destination,
                    days,
                    budget,
                    travel_type
                )

                # Tourist places

                tourist_places = get_tourist_places(
                    destination
                )

                # AI recommendations

                recommendations = get_travel_recommendations(
                    destination,
                    travel_type
                )

                # Weather information

                weather_info = get_weather(
                    destination
                )

                # IBM Granite prompt

                prompt = f"""
                You are an intelligent AI Travel Planning Assistant.

                Create a personalized travel itinerary.

                Starting Location: {source}
                Destination: {destination}
                Travel Date: {travel_date}
                Number of Days: {days}
                Budget: INR {budget}
                Travelers: {travelers}
                Travel Type: {travel_type}
                Transportation: {transport}
                Interests: {preferences}
                Additional Requests: {special_requests}

                Available Tourist Places: {tourist_places}

                Travel Requirements:

                1. Create a day-by-day itinerary.
                2. Suggest tourist attractions.
                3. Recommend accommodation types.
                4. Estimate food and local transport expenses.
                5. Provide a budget breakdown.
                6. Suggest suitable travel activities.
                7. Include safety recommendations.
                8. Consider the selected transportation mode.

                For bus, car and bike, explain the advantages
                and estimated planning considerations.

                Do not invent live prices, schedules,
                availability or booking confirmations.

                Return a clear and organized travel plan.
                """

                # IBM Granite generation

                ai_result = generate_with_granite(prompt)

                # Save results

                st.session_state["travel_plan"] = plan
                st.session_state["places"] = tourist_places
                st.session_state["recommendations"] = recommendations
                st.session_state["weather"] = weather_info
                st.session_state["ai_result"] = ai_result

                st.session_state["destination"] = destination
                st.session_state["source"] = source
                st.session_state["transport"] = transport

            except Exception as error:

                st.error(f"Travel planning error: {error}")


# --------------------------------
# DISPLAY TRAVEL RESULTS
# --------------------------------

if "travel_plan" in st.session_state:

    st.divider()

    st.header("🗺️ Your Smart Travel Plan")

    plan = st.session_state["travel_plan"]

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Destination",
        plan["destination"]
    )

    col2.metric(
        "Trip Duration",
        f'{plan["travel_days"]} Days'
    )

    col3.metric(
        "Total Budget",
        f'₹{plan["budget"]:,.0f}'
    )

    st.subheader("🚘 Transportation")

    selected_transport = st.session_state["transport"]

    st.info(
        transport_details[selected_transport]
    )

    st.subheader("🌤️ Weather Information")

    weather = st.session_state["weather"]

    if "error" not in weather:

        st.write(
            f'City: {weather.get("city", "N/A")}'
        )

        st.write(
            f'Temperature: {weather.get("temperature", "N/A")} °C'
        )

        st.write(
            f'Condition: {weather.get("description", "N/A")}'
        )

    else:

        st.warning(
            "Weather information is currently unavailable."
        )

    st.subheader("📍 Tourist Attractions")

    for place in st.session_state["places"]:

        st.write(f"📌 {place}")

    st.subheader("🤖 AI Travel Recommendations")

    for recommendation in st.session_state["recommendations"]:

        st.write(f"✅ {recommendation}")

    st.subheader("🧠 IBM Granite AI Itinerary")

    ai_result = st.session_state["ai_result"]

    if ai_result:

        st.markdown(ai_result)

    else:

        st.warning(
            "IBM Granite response is unavailable. "
            "Check your watsonx credentials and configuration."
        )

    st.subheader("💰 Budget Estimation")

    daily_budget = budget / days if days else 0

    st.write(f"Total Budget: ₹{budget:,.2f}")

    st.write(f"Estimated Daily Budget: ₹{daily_budget:,.2f}")

    st.subheader("🗺️ Google Maps Navigation")

    map_url = (
        "https://www.google.com/maps/dir/"
        + requests.utils.quote(st.session_state["source"])
        + "/"
        + requests.utils.quote(st.session_state["destination"])
    )

    st.link_button(
        "Open Route in Google Maps",
        map_url
    )

    st.success("🎉 Your travel plan is ready!")


# --------------------------------
# FOOTER
# --------------------------------

st.divider()

st.markdown(
    """
    <center>
    <h4>✈️ AI-Powered Smart Travel Planner</h4>
    <p>Powered by Python, Streamlit and IBM Granite</p>
    <p>Developed by Samyuktha Yalamarthi</p>
    </center>
    """,
    unsafe_allow_html=True
)

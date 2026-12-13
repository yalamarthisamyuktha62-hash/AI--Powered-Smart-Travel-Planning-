import streamlit as st
from dotenv import load_dotenv
import os
import requests
import pandas as pd
import plotly.express as px
from urllib.parse import quote_plus

from weather import get_weather
from ai_agent import generate_day_itinerary


# ==========================================
# 1. LOAD ENVIRONMENT VARIABLES
# ==========================================

load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))


# ==========================================
# 2. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Smart Travel Planner",
    page_icon="✈️",
    layout="wide"
)


# ==========================================
# 3. CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #e0f7fa, #f3e5f5);
}

h1 {
    color: #4527a0;
    text-align: center;
}

h2, h3 {
    color: #00695c;
}

div.stButton > button {
    background-color: #6a1b9a;
    color: white;
    border-radius: 12px;
    height: 3em;
    font-weight: bold;
}

div.stButton > button:hover {
    background-color: #00897b;
    color: white;
}

.stTabs [data-baseweb="tab-list"] {
    gap: 5px;
    flex-wrap: nowrap;
}

.stTabs [data-baseweb="tab"] {
    background-color: #ffffff;
    border-radius: 10px;
    padding: 12px 15px;
    font-weight: bold;
}

.stTabs [aria-selected="true"] {
    background-color: #6a1b9a;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 4. TOURIST ATTRACTIONS FUNCTION
# ==========================================

@st.cache_data(ttl=3600)
def get_attractions(destination):

    city = destination.strip().lower()

    famous_places = {
        "hyderabad": [
            "Charminar",
            "Golconda Fort",
            "Salar Jung Museum",
            "Chowmahalla Palace",
            "Hussain Sagar",
            "Qutb Shahi Tombs",
            "Ramoji Film City",
            "Birla Mandir, Hyderabad",
            "Mecca Masjid",
            "Nehru Zoological Park",
            "Lumbini Park",
            "Falaknuma Palace"
        ]
    }

    url = "https://en.wikipedia.org/w/api.php"

    try:

        if city in famous_places:
            titles = famous_places[city]

        else:

            response = requests.get(
                url,
                params={
                    "action": "query",
                    "list": "search",
                    "srsearch": f"tourist attractions in {destination}",
                    "srlimit": 8,
                    "format": "json"
                },
                headers={
                    "User-Agent": "SmartTravelPlanner/1.0"
                },
                timeout=15
            )

            response.raise_for_status()

            results = response.json()["query"]["search"]

            titles = [
                item["title"]
                for item in results
            ]

        if not titles:
            return []

        response = requests.get(
            url,
            params={
                "action": "query",
                "titles": "|".join(titles),
                "prop": "extracts|pageimages|info",
                "exintro": 1,
                "explaintext": 1,
                "pithumbsize": 500,
                "inprop": "url",
                "format": "json"
            },
            headers={
                "User-Agent": "SmartTravelPlanner/1.0"
            },
            timeout=15
        )

        response.raise_for_status()

        pages = response.json()["query"]["pages"]

        attractions = []

        for page in pages.values():

            if "missing" in page:
                continue

            attractions.append({
                "title": page["title"],
                "description": page.get("extract", ""),
                "image": page.get("thumbnail", {}).get("source"),
                "url": page.get("fullurl", "")
            })

        return attractions

    except Exception as e:

        st.error(f"Could not load attractions: {e}")

        return []


# ==========================================
# 5. PROJECT TITLE
# ==========================================

st.title("✈️ AI-Powered Smart Travel Planner")

st.markdown(
    "### 🌍 Your Intelligent Travel Companion"
)

st.write(
    "Plan your journey with smart AI travel recommendations!"
)

st.divider()


# ==========================================
# 6. TRAVEL DETAILS
# ==========================================

st.subheader("🧳 Enter Your Travel Details")

col1, col2 = st.columns(2)

with col1:

    source = st.text_input(
        "📍 Starting Location",
        "Vijayawada"
    )

    destination = st.text_input(
        "🌎 Destination",
        "Hyderabad"
    )

    travellers = st.number_input(
        "👨‍👩‍👧 Number of Travellers",
        min_value=1,
        max_value=20,
        value=2
    )


with col2:

    days = st.number_input(
        "📅 Number of Days",
        min_value=1,
        max_value=30,
        value=5
    )

    budget = st.number_input(
        "💰 Total Budget (₹)",
        min_value=1000,
        value=15000
    )

    trip_type = st.selectbox(
        "🎯 Trip Category",
        [
            "Low Budget",
            "Medium Budget",
            "High Budget",
            "Family Trip",
            "Short Trip",
            "Adventure Trip",
            "Group Trip"
        ]
    )


# ==========================================
# 7. TRANSPORTATION
# ==========================================

transport = st.multiselect(
    "🚗 Preferred Transportation",
    [
        "✈️ Flight",
        "🚌 Bus",
        "🚆 Train",
        "🏍️ Bike",
        "🚗 Car",
        "🚕 Taxi"
    ],
    default=[
        "🚌 Bus",
        "🚆 Train"
    ]
)


# ==========================================
# 8. HOTEL PREFERENCE
# ==========================================

hotel_type = st.selectbox(
    "🏨 Accommodation Preference",
    [
        "Budget Hotel",
        "Hostel",
        "Standard Hotel",
        "Luxury Hotel",
        "Family Hotel"
    ]
)


# ==========================================
# 9. TRAVEL INTERESTS
# ==========================================

preferences = st.multiselect(
    "⭐ Your Interests",
    [
        "Nature",
        "Historical Places",
        "Adventure",
        "Shopping",
        "Food",
        "Family Activities",
        "Beaches"
    ]
)


st.divider()


# ==========================================
# 10. PLAN MY TRIP BUTTON
# ==========================================

if st.button(
    "🚀 PLAN MY TRIP",
    use_container_width=True
):

    if not source.strip() or not destination.strip():

        st.error("Please enter your locations.")

    else:

        st.session_state["trip_planned"] = True

        st.success("Your travel details are saved for this session!")


# ==========================================
# 11. PERSONALIZED TRAVEL DASHBOARD
# ==========================================

st.header("🌈 Your Personalized Travel Dashboard")

tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "🌦️ Weather",
    "💰 Budget",
    "🚗 Travel",
    "🏨 Hotels",
    "📍 Attractions",
    "🗺️ Maps"
])


# ==========================================
# TAB 1: WEATHER
# ==========================================

with tab1:

    st.subheader("🌦️ Weather Information")

    if st.button("🌤️ Check Weather", key="weather_btn"):

        try:

            weather = get_weather(destination)

            if not isinstance(weather, dict):

                st.error("Weather information is unavailable.")

            elif "error" in weather:

                st.error(weather["error"])

            else:

                st.subheader(
                    f'{weather["emoji"]} Weather in {weather["city"]}'
                )

                c1, c2, c3 = st.columns(3)

                c1.metric(
                    "🌡️ Temperature",
                    f'{weather["temperature"]} °C'
                )

                c2.metric(
                    "💧 Humidity",
                    f'{weather["humidity"]}%'
                )

                c3.metric(
                    "🌬️ Wind Speed",
                    f'{weather["wind_speed"]} km/h'
                )

                st.write("Condition:", weather["condition"])

                st.write(
                    "Feels Like:",
                    f'{weather["feels_like"]} °C'
                )

                st.write(
                    "Visibility:",
                    f'{weather["visibility"]} km'
                )

        except Exception as e:

            st.error(f"Weather error: {e}")


# ==========================================
# TAB 2: BUDGET
# ==========================================

with tab2:

    st.subheader("💰 Smart Budget Estimation")

    flight_budget = budget * 0.40
    hotel_budget = budget * 0.45
    transport_budget = budget * 0.15

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "✈️ Flight Allocation",
        f"₹{flight_budget:,.0f}"
    )

    c2.metric(
        "🏨 Hotel Allocation",
        f"₹{hotel_budget:,.0f}"
    )

    c3.metric(
        "🚗 Transport Allocation",
        f"₹{transport_budget:,.0f}"
    )

    st.success(
        f"Total Budget: ₹{budget:,.0f}"
    )

    st.caption(
        "Illustrative budget allocation only. Actual costs may vary."
    )


# ==========================================
# TAB 3: TRANSPORT
# ==========================================

with tab3:

    st.subheader("🚗 Transportation Recommendations")

    st.write("Starting Location:", source)
    st.write("Destination:", destination)

    st.write("Selected Transportation:")

    for item in transport:
        st.info(item)

    st.caption(
        "Sample suggestions only. Live fares and availability are not connected."
    )


# ==========================================
# TAB 4: HOTELS
# ==========================================

with tab4:

    st.subheader("🏨 Hotel Suggestions")

    st.write("Destination:", destination)
    st.write("Hotel Preference:", hotel_type)
    st.write("Total Budget:", f"₹{budget:,}")

    st.info(
        "Hotel suggestions are based on your selected accommodation preference."
    )

    st.caption(
        "Live hotel availability is not connected."
    )


# ==========================================
# TAB 5: TOURIST ATTRACTIONS
# ==========================================

with tab5:

    st.subheader("📍 Tourist Attractions")

    st.write(
        f"Explore famous places in {destination}"
    )

    if st.button("🔍 Find Attractions", key="attractions_btn"):

        with st.spinner("Loading tourist attractions..."):

            attractions = get_attractions(destination)

        if attractions:

            for place in attractions:

                st.markdown(
                    f"### 📌 {place['title']}"
                )

                if place["image"]:

                    st.image(
                        place["image"],
                        width=300
                    )

                st.write(
                    place["description"][:500]
                )

                if place["url"]:

                    st.markdown(
                        f"[Read More]({place['url']})"
                    )

                st.divider()

        else:

            st.warning("No tourist attractions found.")


# ==========================================
# TAB 6: GOOGLE MAPS
# ==========================================

with tab6:

    st.subheader("🗺️ Google Maps Route")

    st.write("Starting Location:", source)
    st.write("Destination:", destination)

    map_url = (
        "https://www.google.com/maps/dir/"
        f"{quote_plus(source)}/"
        f"{quote_plus(destination)}"
    )

    st.link_button(
        "🗺️ Open Route in Google Maps",
        map_url
    )


# ==========================================
# 12. TRAVEL ANALYTICS DASHBOARD
# ==========================================

st.divider()

st.header("📊 Travel Analytics Dashboard")

st.write(
    "Track your trip expenses and monitor your remaining budget."
)

st.subheader("💰 Enter Your Actual Expenses")

col1, col2 = st.columns(2)

with col1:

    hotel_expense = st.number_input(
        "🏨 Hotel Expenses (₹)",
        min_value=0,
        value=0,
        key="hotel_expense"
    )

    transport_expense = st.number_input(
        "🚗 Transport Expenses (₹)",
        min_value=0,
        value=0,
        key="transport_expense"
    )

    food_expense = st.number_input(
        "🍔 Food Expenses (₹)",
        min_value=0,
        value=0,
        key="food_expense"
    )

with col2:

    activities_expense = st.number_input(
        "🎟️ Activities Expenses (₹)",
        min_value=0,
        value=0,
        key="activities_expense"
    )

    other_expense = st.number_input(
        "🛍️ Other Expenses (₹)",
        min_value=0,
        value=0,
        key="other_expense"
    )


# ==========================================
# TOTAL EXPENSE CALCULATION
# ==========================================

total_expenses = (
    hotel_expense
    + transport_expense
    + food_expense
    + activities_expense
    + other_expense
)

remaining_budget = budget - total_expenses

daily_budget = budget / days


# ==========================================
# BUDGET SUMMARY
# ==========================================

st.subheader("📈 Budget Summary")

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "💰 Total Budget",
    f"₹{budget:,.0f}"
)

c2.metric(
    "💸 Total Expenses",
    f"₹{total_expenses:,.0f}"
)

c3.metric(
    "💚 Remaining Budget",
    f"₹{remaining_budget:,.0f}"
)

c4.metric(
    "📅 Daily Budget",
    f"₹{daily_budget:,.0f}"
)


if remaining_budget >= 0:

    st.success(
        f"You have ₹{remaining_budget:,.0f} remaining!"
    )

else:

    st.error(
        f"You exceeded your budget by ₹{abs(remaining_budget):,.0f}!"
    )


# ==========================================
# EXPENSE DATA
# ==========================================

expense_data = pd.DataFrame({
    "Category": [
        "Hotel",
        "Transport",
        "Food",
        "Activities",
        "Other"
    ],
    "Amount": [
        hotel_expense,
        transport_expense,
        food_expense,
        activities_expense,
        other_expense
    ]
})


# ==========================================
# EXPENSE PIE CHART
# ==========================================

st.subheader("🥧 Expense Distribution")

if total_expenses > 0:

    fig = px.pie(
        expense_data,
        names="Category",
        values="Amount",
        title="Trip Expense Breakdown",
        hole=0.4
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

else:

    st.info(
        "Enter your expenses to view the expense distribution chart."
    )


# ==========================================
# CATEGORY-WISE BAR CHART
# ==========================================

st.subheader("📊 Category-wise Expenses")

fig2 = px.bar(
    expense_data,
    x="Category",
    y="Amount",
    color="Category",
    title="Expense Comparison",
    text="Amount"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)


# ==========================================
# BUDGET PROGRESS
# ==========================================

st.subheader("🎯 Budget Usage")

if budget > 0:

    progress = min(
        total_expenses / budget,
        1.0
    )

    st.progress(progress)

    st.write(
        f"Budget Used: {progress * 100:.1f}%"
    )


# ==========================================
# DAILY EXPENSE TRACKER
# ==========================================

st.subheader("📅 Daily Expense Tracker")

daily_expenses = []

for day in range(1, int(days) + 1):

    expense = st.number_input(
        f"Day {day} Expenses (₹)",
        min_value=0,
        value=0,
        key=f"daily_expense_{day}"
    )

    daily_expenses.append({
        "Day": f"Day {day}",
        "Expense": expense
    })


daily_df = pd.DataFrame(daily_expenses)

st.subheader("📈 Daily Expense Chart")

fig3 = px.bar(
    daily_df,
    x="Day",
    y="Expense",
    title="Day-wise Travel Expenses",
    text="Expense"
)

st.plotly_chart(
    fig3,
    use_container_width=True
)


st.info(
    "Note: Enter your actual expenses to track your trip spending. "
    "These values are session-based and are not permanently stored."
)


# ==========================================
# 13. DAY-BY-DAY ITINERARY
# ==========================================

st.divider()

st.header("📅 Day-by-Day Travel Itinerary")

st.write(
    f"Your {int(days)} Days Trip: {source} to {destination}"
)

st.info(
    "IBM Granite generates a personalized itinerary for each day of your trip."
)


if st.button(
    "✨ GENERATE DAY-BY-DAY ITINERARY",
    use_container_width=True
):

    if not source.strip() or not destination.strip():

        st.error("Please enter starting location and destination.")

    else:

        for day in range(1, int(days) + 1):

            st.subheader(
                f"📅 Day {day} — {destination}"
            )

            with st.spinner(
                f"IBM Granite is generating Day {day}..."
            ):

                try:

                    plan = generate_day_itinerary(
                        day_number=day,
                        total_days=int(days),
                        destination=destination,
                        source=source,
                        budget=budget,
                        trip_type=trip_type,
                        transport=transport,
                        hotel_type=hotel_type,
                        preferences=preferences,
                        travellers=int(travellers)
                    )

                    if plan:
                        st.markdown(plan)

                    else:
                        st.warning(
                            f"Day {day} itinerary is empty."
                        )

                except Exception as e:

                    st.error(
                        f"Day {day} itinerary error: {e}"
                    )

            st.divider()

        st.success(
            "Your complete day-by-day itinerary is ready! ❤️"
        )


# ==========================================
# 14. FOOTER
# ==========================================

st.divider()

st.markdown(
    """
    <center>
    <b>Powered by IBM Granite | AI Smart Travel Planner</b>
    <br>
    Your Intelligent Travel Companion ✈️
    </center>
    """,
    unsafe_allow_html=True
)

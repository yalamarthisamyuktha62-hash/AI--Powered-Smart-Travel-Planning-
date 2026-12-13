
import streamlit as st
import pandas as pd
import plotly.express as px
import requests
from datetime import date

st.set_page_config(page_title="AI Smart Travel Planner", page_icon="✈️", layout="wide")

st.title("✈️ AI-Powered Smart Travel Planner")
st.caption("Plan your trip, explore places, manage your budget and track expenses.")

# --- Trip inputs ---
st.sidebar.header("🌍 Trip Details")
destination = st.sidebar.text_input("Destination", "Hyderabad")
travel_days = st.sidebar.number_input("Number of days", min_value=1, max_value=30, value=3)
budget = st.sidebar.number_input("Total budget (₹)", min_value=1000, value=10000, step=500)
travel_type = st.sidebar.selectbox("Travel type", ["Solo", "Family", "Friends", "Couple", "Business"])
start_date = st.sidebar.date_input("Start date", value=date.today())

# --- Helpers ---
@st.cache_data(ttl=1800, show_spinner=False)
def get_coordinates(place):
    url = "https://geocoding-api.open-meteo.com/v1/search"
    response = requests.get(url, params={"name": place, "count": 1, "language": "en", "format": "json"}, timeout=15)
    response.raise_for_status()
    results = response.json().get("results", [])
    return results[0] if results else None

@st.cache_data(ttl=1800, show_spinner=False)
def get_weather(latitude, longitude):
    url = "https://api.open-meteo.com/v1/forecast"
    response = requests.get(url, params={
        "latitude": latitude, "longitude": longitude,
        "current": "temperature_2m,relative_humidity_2m,apparent_temperature,weather_code",
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_probability_max",
        "timezone": "auto", "forecast_days": 3
    }, timeout=15)
    response.raise_for_status()
    return response.json()

@st.cache_data(ttl=3600, show_spinner=False)
def get_nearby_places(latitude, longitude):
    query = f"""
    [out:json][timeout:20];
    (
      node(around:5000,{latitude},{longitude})[tourism~"hotel|hostel|guest_house|attraction|museum|viewpoint"];
      way(around:5000,{latitude},{longitude})[tourism~"hotel|hostel|guest_house|attraction|museum|viewpoint"];
      node(around:5000,{latitude},{longitude})[historic];
    );
    out center tags 30;
    """
    response = requests.post("https://overpass-api.de/api/interpreter", data=query, timeout=30)
    response.raise_for_status()
    return response.json().get("elements", [])

def place_name(item):
    tags = item.get("tags", {})
    return tags.get("name") or tags.get("tourism") or tags.get("historic") or "Unnamed place"

# --- Dashboard ---
st.subheader("📊 Travel Dashboard")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Destination", destination or "Not set")
c2.metric("Trip duration", f"{travel_days} days")
c3.metric("Total budget", f"₹{budget:,.0f}")
c4.metric("Travel type", travel_type)
st.progress(min(float(budget) / max(float(budget), 1), 1.0), text="Budget planned")

tabs = st.tabs([
    "🏠 Dashboard", "🌦️ Weather", "🗺️ Map", "💰 Budget",
    "🏨 Hotels", "📍 Attractions", "🗓️ Itinerary",
    "🧾 Expense Tracker", "📈 Expense Charts"
])

with tabs[0]:
    st.subheader("Your trip at a glance")
    st.write(f"Your trip to **{destination}** is planned for **{travel_days} days** starting **{start_date}**.")
    st.info("Use the tabs to check weather, discover nearby places, view a sample itinerary and record expenses.")
    st.caption("Note: This starter version uses public data services and a sample itinerary. Connect an AI model/API to generate truly personalized AI plans.")

location = None
if destination.strip():
    try:
        with st.spinner("Finding destination..."):
            location = get_coordinates(destination.strip())
    except Exception as exc:
        st.warning(f"Could not retrieve destination data right now: {exc}")

with tabs[1]:
    st.subheader("🌦️ Destination Weather")
    if location:
        try:
            weather = get_weather(location["latitude"], location["longitude"])
            current = weather.get("current", {})
            a, b, c = st.columns(3)
            a.metric("Temperature", f'{current.get("temperature_2m", "—")} °C')
            b.metric("Feels like", f'{current.get("apparent_temperature", "—")} °C')
            c.metric("Humidity", f'{current.get("relative_humidity_2m", "—")} %')
            daily = weather.get("daily", {})
            if daily.get("time"):
                weather_df = pd.DataFrame({
                    "Date": daily["time"],
                    "Max temp (°C)": daily["temperature_2m_max"],
                    "Min temp (°C)": daily["temperature_2m_min"],
                    "Rain chance (%)": daily["precipitation_probability_max"]
                })
                st.dataframe(weather_df, use_container_width=True, hide_index=True)
        except Exception as exc:
            st.error(f"Weather service is unavailable: {exc}")
    else:
        st.info("Enter a valid destination in the sidebar to see its weather.")

with tabs[2]:
    st.subheader("🗺️ Destination Map")
    if location:
        st.write(f"Map location: {location.get('name', destination)}, {location.get('country', '')}")
        st.map(pd.DataFrame({"lat": [location["latitude"]], "lon": [location["longitude"]]}))
        st.caption("Map uses the destination coordinates returned by Open-Meteo.")
    else:
        st.info("Enter a valid destination in the sidebar to display the map.")

places = []
if location:
    try:
        with st.spinner("Searching OpenStreetMap for nearby places..."):
            places = get_nearby_places(location["latitude"], location["longitude"])
    except Exception:
        places = []

with tabs[3]:
    st.subheader("💰 Suggested Budget Breakdown")
    categories = ["Accommodation", "Food", "Transport", "Activities", "Emergency"]
    percentages = [35, 25, 15, 15, 10]
    budget_df = pd.DataFrame({"Category": categories, "Suggested amount (₹)": [round(budget*p/100) for p in percentages], "Share (%)": percentages})
    st.dataframe(budget_df, use_container_width=True, hide_index=True)
    fig = px.pie(budget_df, values="Suggested amount (₹)", names="Category", title="Suggested budget allocation")
    st.plotly_chart(fig, use_container_width=True)
    st.caption("These are editable planning estimates, not live prices.")

with tabs[4]:
    st.subheader("🏨 Nearby Hotel Suggestions")
    hotels = [p for p in places if p.get("tags", {}).get("tourism") in ["hotel", "hostel", "guest_house"]]
    if hotels:
        for item in hotels[:15]:
            st.write("• " + place_name(item))
    else:
        st.info("No hotel listings were returned. Try another destination or check again later.")
    st.caption("Listings come from OpenStreetMap and may be incomplete. Verify availability and prices directly.")

with tabs[5]:
    st.subheader("📍 Tourist Attractions")
    attractions = [p for p in places if p.get("tags", {}).get("tourism") in ["attraction", "museum", "viewpoint"] or "historic" in p.get("tags", {})]
    if attractions:
        for item in attractions[:20]:
            st.write("• " + place_name(item))
    else:
        st.info("No attraction listings were returned for this destination.")
    st.caption("Listings come from OpenStreetMap; confirm opening hours before visiting.")

with tabs[6]:
    st.subheader("🗓️ Day-by-Day Sample Itinerary")
    sample_activities = [
        ("Arrival and local exploration", "Arrive, check in, explore the nearby area and enjoy local food."),
        ("Popular attractions", "Visit major tourist attractions and take breaks for meals."),
        ("Culture and shopping", "Explore cultural places, markets and local experiences."),
        ("Relax and return", "Enjoy a relaxed morning, buy souvenirs and prepare for departure.")
    ]
    for day in range(int(travel_days)):
        title, activity = sample_activities[min(day, len(sample_activities)-1)]
        with st.expander(f"Day {day+1} — {title}", expanded=(day == 0)):
            st.write(activity)
            st.write("**Tip:** Check travel time, opening hours and local conditions before leaving.")
    st.caption("This is a sample template, not an AI-generated or destination-verified itinerary.")

# Keep expenses during the current Streamlit session
if "expenses" not in st.session_state:
    st.session_state.expenses = []

with tabs[7]:
    st.subheader("🧾 Daily Expense Tracker")
    with st.form("expense_form", clear_on_submit=True):
        expense_date = st.date_input("Expense date", value=date.today())
        category = st.selectbox("Category", ["Food", "Hotel", "Transport", "Shopping", "Activities", "Other"])
        description = st.text_input("Description", placeholder="Example: Lunch")
        amount = st.number_input("Amount (₹)", min_value=1, value=100, step=10)
        submitted = st.form_submit_button("Add Expense")
    if submitted:
        st.session_state.expenses.append({
            "Date": str(expense_date), "Category": category,
            "Description": description, "Amount (₹)": float(amount)
        })
        st.success("Expense added!")
    if st.session_state.expenses:
        expense_df = pd.DataFrame(st.session_state.expenses)
        st.dataframe(expense_df, use_container_width=True, hide_index=True)
        total_spent = expense_df["Amount (₹)"].sum()
        st.metric("Total spent", f"₹{total_spent:,.2f}")
        st.metric("Remaining from planned budget", f"₹{budget-total_spent:,.2f}")
        st.download_button("Download expenses as CSV", expense_df.to_csv(index=False).encode("utf-8"), "travel_expenses.csv", "text/csv")
        if st.button("Clear all expenses"):
            st.session_state.expenses = []
            st.rerun()
    else:
        st.info("No expenses added yet. Add your first expense using the form above.")

with tabs[8]:
    st.subheader("📈 Daily Expense Charts")
    if st.session_state.expenses:
        expense_df = pd.DataFrame(st.session_state.expenses)
        daily_df = expense_df.groupby("Date", as_index=False)["Amount (₹)"].sum()
        fig_daily = px.bar(daily_df, x="Date", y="Amount (₹)", title="Expenses by day")
        st.plotly_chart(fig_daily, use_container_width=True)
        category_df = expense_df.groupby("Category", as_index=False)["Amount (₹)"].sum()
        fig_category = px.pie(category_df, names="Category", values="Amount (₹)", title="Expenses by category")
        st.plotly_chart(fig_category, use_container_width=True)
    else:
        st.info("Add expenses in the Expense Tracker tab to see your charts.")

st.divider()
st.caption("Built with Python, Streamlit, Open-Meteo and OpenStreetMap. Public API data may be incomplete or temporarily unavailable.")

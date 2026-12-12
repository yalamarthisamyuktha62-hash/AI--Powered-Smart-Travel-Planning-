# ✈️ AI-Powered Smart Travel Planning

<h3 align="center">Your Intelligent AI Travel Planning Assistant</h3>

<p align="center">
  Plan Smarter | Travel Better | Explore the World
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python">
  <img src="https://img.shields.io/badge/Streamlit-Frontend-red?logo=streamlit">
  <img src="https://img.shields.io/badge/IBM-Granite-blue">
  <img src="https://img.shields.io/badge/IBM-watsonx.ai-purple">
  <img src="https://img.shields.io/badge/OpenWeather-API-orange">
  <img src="https://img.shields.io/badge/Google-Maps-green">
</p>

---

## 📌 1. Project Overview

The AI-Powered Smart Travel Planner is an intelligent multi-agent travel planning application developed using Python, Streamlit, IBM Granite, and IBM watsonx.ai.

The application helps users plan their trips efficiently by providing AI-generated travel itineraries, hotel recommendations, tourist attractions, weather updates, Google Maps integration, and estimated travel budgets.

The main objective is to simplify travel planning through Artificial Intelligence and automation.

---

## 🎯 2. Project Objectives

- Automate travel planning using Artificial Intelligence.
- Generate personalized travel itineraries.
- Recommend hotels and tourist attractions.
- Provide destination-based weather information.
- Integrate Google Maps for navigation.
- Estimate travel expenses and budgets.
- Improve the overall travel planning experience.

---

## 🛠️ 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend Development |
| Streamlit | User Interface |
| IBM Granite | AI Language Model |
| IBM watsonx.ai | AI Platform |
| OpenWeather API | Weather Information |
| Google Maps API | Maps and Navigation |
| IBM Bob | AI Development Assistant |

---

## ✨ 4. Key Features

### 🤖 4.1 AI-Powered Travel Planning
- AI-generated travel recommendations.
- Personalized trip planning.
- Intelligent travel suggestions.

### 🏨 4.2 Hotel Recommendations
- Destination-based hotel suggestions.
- Accommodation recommendations.

### 📍 4.3 Tourist Attractions
- Discover popular tourist destinations.
- Explore famous attractions.
- Get destination recommendations.

### 🌤️ 4.4 Weather Information
- Weather updates using OpenWeather API.
- Destination-based weather information.

### 🗺️ 4.5 Google Maps Integration
- Google Maps integration.
- Location information.
- Maps and route exploration.

### 📅 4.6 Day-by-Day Travel Itinerary
- Generate customized travel schedules.
- Organize activities by day.
- Plan trips efficiently.

### 💰 4.7 Travel Budget Estimation
- Estimated travel expenses.
- Budget-based trip planning.
- Better expense management.

---

## 🏗️ 5. Project Architecture

The application follows a modular architecture connecting the user interface, Python backend, AI services, and external APIs.

```text
                    USER
                      |
                      v
                STREAMLIT UI
                      |
                      v
               PYTHON BACKEND
                      |
          +-----------+-----------+
          |           |           |
          v           v           v
        IBM AI     WEATHER      GOOGLE
       GRANITE       API         MAPS
          |           |           |
          +-----------+-----------+
                      |
                      v
                TRAVEL PLANNER
                      |
          +-----------+-----------+
          |           |           |
          v           v           v
        HOTELS   ATTRACTIONS    BUDGET
          |           |           |
          +-----------+-----------+
                      |
                      v
              FINAL TRAVEL PLAN
                      |
                      v
                  USER OUTPUT
```

---

## 🔄 6. Project Development Process

### Step 1: Requirement Analysis

- Identify travel planning requirements.
- Understand user preferences.
- Define application features.

### Step 2: Frontend Development

- Develop the user interface using Streamlit.
- Create interactive input forms.
- Design user-friendly pages.

### Step 3: Backend Development

- Implement application logic using Python.
- Connect frontend and backend components.
- Process user travel requests.

### Step 4: AI Integration

- Integrate IBM Granite.
- Connect IBM watsonx.ai.
- Generate AI-powered travel recommendations.

### Step 5: API Integration

- Integrate OpenWeather API.
- Connect Google Maps.
- Retrieve relevant travel information.

### Step 6: Travel Plan Generation

- Generate travel itineraries.
- Provide hotel recommendations.
- Suggest tourist attractions.
- Estimate travel budgets.

### Step 7: Testing and Deployment

- Test application functionality.
- Validate API integrations.
- Fix errors and improve performance.
- Deploy the application.

---

## ⚙️ 7. Installation and Setup

### Prerequisites

Make sure you have installed:

- Python 3.x
- Git
- Visual Studio Code
- Required API credentials

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the Project Folder

```bash
cd AI--Powered-Smart-Travel-Planning-
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

**Mac/Linux:**

```bash
source venv/bin/activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Configure API Credentials

Configure the required API credentials:

- IBM watsonx.ai API credentials.
- OpenWeather API key.
- Google Maps API key.

**Note:** Never upload API keys or passwords directly to GitHub.

### Step 7: Run the Application

```bash
streamlit run app.py
```

---

## 📂 8. Project Structure

```text
AI-Powered-Smart-Travel-Planning/
│
├── app.py
│
├── requirements.txt
│
├── README.md
│
├── .gitignore
│
├── .streamlit/
│   └── config.toml
│
├── config/
│   └── configuration.py
│
├── agents/
│   ├── travel_agent.py
│   ├── hotel_agent.py
│   ├── attraction_agent.py
│   └── budget_agent.py
│
├── services/
│   ├── ai_service.py
│   ├── weather_service.py
│   ├── maps_service.py
│   └── travel_service.py
│
├── utils/
│   ├── helper.py
│   └── validators.py
│
├── assets/
│   ├── images/
│   └── styles/
│
└── tests/
    ├── test_ai.py
    ├── test_weather.py
    └── test_travel.py
```

**Note:** This is a recommended project structure. Update the folders and filenames according to your actual GitHub repository.

---

## 🔐 9. API Configuration and Security

The application uses external API services to provide travel information.

### Required API Services

- IBM watsonx.ai
- OpenWeather API
- Google Maps API

### Security Guidelines

- Never expose API keys publicly.
- Use environment variables for sensitive credentials.
- Add `.env` to `.gitignore`.
- Never commit passwords or secret tokens to GitHub.

---

## 🚀 10. Future Enhancements

- 🎙️ Voice-based travel assistance.
- 🌐 Multi-language travel recommendations.
- ✈️ Flight booking integration.
- 🏨 Real-time hotel availability.
- 🤖 Advanced AI travel agents.
- 👤 Personalized travel experiences.
- 📱 Mobile application support.
- 💳 Advanced travel budget management.

---

## 🌍 11. Applications

- Personal vacation planning.
- Family trip planning.
- Business travel planning.
- Tourism and hospitality.
- Budget-friendly travel management.
- Personalized destination exploration.

---

## 🎓 12. Project Information

| Category | Details |
|---|---|
| Project Name | AI-Powered Smart Travel Planning |
| Domain | Artificial Intelligence / Travel and Tourism |
| Programming Language | Python |
| Frontend | Streamlit |
| AI Technology | IBM Granite |
| AI Platform | IBM watsonx.ai |
| Weather API | OpenWeather |
| Maps API | Google Maps |
| Development Assistant | IBM Bob |

---

## 👨‍💻 13. Author

Developed as an AI-powered smart travel planning project using Python, Streamlit, and IBM AI technologies.

---

---

## 🛠️ 14. Development

This project is developed using Python, Streamlit, IBM Granite, and IBM watsonx.ai to provide an intelligent and user-friendly travel planning experience.

### Development Tools
- Python for backend development.
- Streamlit for frontend development.
- IBM Granite for AI-powered recommendations.
- IBM watsonx.ai for AI integration.
- OpenWeather API for weather information.
- Google Maps API for location and navigation.

### Development Approach
- Requirement analysis and project planning.
- Frontend and backend development.
- AI model integration.
- External API integration.
- Application testing and debugging.
- Continuous improvement and maintenance.

### Contribution

Contributions are welcome!

1. Fork this repository.
2. Create a new branch.
3. Make your changes.
4. Commit your changes.
5. Submit a Pull Request.

---

## 📜 15. License

This project is intended to be released under the MIT License.

The MIT License permits users to use, copy, modify, merge, publish, distribute, sublicense, and sell copies of the software, subject to its terms.

To apply this license, add a `LICENSE` file to the root directory of your repository containing the official MIT License text.

**Note:** Use the MIT License only if you, as the project owner, choose to release your project under those terms.

---

## 🙏 Acknowledgements

Special thanks to:

- IBM for Granite and watsonx.ai technologies.
- Streamlit for the web application framework.
- OpenWeather for weather information.
- Google Maps for mapping services.
- Python community for development support.

---
**Thank you for visiting! ✈️**

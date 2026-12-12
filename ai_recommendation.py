def get_travel_recommendations(destination, travel_type):

    recommendations = {
        "Solo": [
            "Visit popular tourist attractions.",
            "Choose safe and affordable accommodation.",
            "Explore local food."
        ],

        "Family": [
            "Visit family-friendly attractions.",
            "Choose comfortable accommodation.",
            "Plan activities for all age groups."
        ],

        "Friends": [
            "Explore adventure activities.",
            "Visit popular hangout places.",
            "Enjoy local restaurants."
        ],

        "Couple": [
            "Visit romantic destinations.",
            "Explore beautiful sightseeing spots.",
            "Plan a relaxing trip."
        ],

        "Business": [
            "Choose accommodation near business areas.",
            "Plan transportation in advance.",
            "Keep your schedule organized."
        ]
    }

    return recommendations.get(
        travel_type,
        ["Explore popular attractions in " + destination]
    )

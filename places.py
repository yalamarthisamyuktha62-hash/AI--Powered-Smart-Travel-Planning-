def get_tourist_places(destination):

    places = {
        "hyderabad": [
            "Charminar",
            "Golconda Fort",
            "Hussain Sagar Lake",
            "Ramoji Film City",
            "Salar Jung Museum"
        ],

        "delhi": [
            "India Gate",
            "Red Fort",
            "Qutub Minar",
            "Lotus Temple",
            "Humayun's Tomb"
        ],

        "mumbai": [
            "Gateway of India",
            "Marine Drive",
            "Juhu Beach",
            "Elephanta Caves",
            "Siddhivinayak Temple"
        ],

        "bangalore": [
            "Lalbagh Botanical Garden",
            "Bangalore Palace",
            "Cubbon Park",
            "ISKCON Temple",
            "Nandi Hills"
        ]
    }

    return places.get(
        destination.lower(),
        ["Explore popular tourist attractions in " + destination]
    )

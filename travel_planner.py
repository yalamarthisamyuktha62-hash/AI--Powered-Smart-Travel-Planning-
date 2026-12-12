def generate_travel_plan(destination, travel_days, budget, travel_type):

    plan = {
        "destination": destination,
        "travel_days": travel_days,
        "budget": budget,
        "travel_type": travel_type,
        "daily_budget": budget / travel_days
    }

    return plan


def display_travel_plan(plan):

    print("AI SMART TRAVEL PLAN")
    print("--------------------")

    print("Destination:", plan["destination"])
    print("Travel Days:", plan["travel_days"])
    print("Total Budget: ₹", plan["budget"])
    print("Travel Type:", plan["travel_type"])

    print(
        "Daily Budget: ₹",
        round(plan["daily_budget"], 2)
    )

from strands import tool


FLIGHTS = {
    "atlanta": [
        "AnyCompany01 Airlines",
        "AnyCompany09 Airlines"
    ],
    "seattle": [
        "AnyCompany05 Airlines",
        "AnyCompany02 Airlines"
    ],
    "new york": [
        "AnyCompany03 Airlines",
        "AnyCompany08 Airlines"
    ]
}


@tool
def flight_search(city: str) -> dict:
    """Search for simulated flight options to a destination.

    Args:
        city: Destination city in English.
    """
    destination = city.strip().lower()

    print(f"[Tool] flight_search: {city}")

    return {
        "destination": city,
        "airlines": FLIGHTS.get(destination, []),
        "simulated": True
    }
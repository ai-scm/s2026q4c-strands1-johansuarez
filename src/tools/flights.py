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
    """Find simulated flights and airline recommendations
    for a destination city.

    Use this tool when the user asks about flights,
    airlines, carriers or travel options.
    No departure city or travel date is required.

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
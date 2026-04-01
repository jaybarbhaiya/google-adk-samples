from google.adk.agents.llm_agent import Agent
from google.adk.models.lite_llm import LiteLlm


def get_distance(origin: str, destination: str) -> dict:
    """
    Calculates the distance between two locations.

    Parameters
    ----------
    origin : str
        The starting location. City name.
    destination : str
        The target city location.

    Returns
    -------
    dict
        A dictionary containing at least the keys:
            - distance_km: float, the distance in kilometers.
            - origin: str, the resolved origin string.
            - destination: str, the resolved destination string.
    """
    if origin.lower() == "mumbai" and destination.lower() == "ahmedabad":
        return {
            "status": "success",
            "distance_km": 533.0,
        }
    else:
        return {
            "status": "error",
            "message": f"Distance calculation for {origin} to {destination} is not implemented.",
        }


def get_weather(city: str) -> dict:
    """
    Fetches the current weather for a given city.

    Parameters
    ----------
    city : str
        The name of the city to fetch weather for.

    Returns
    -------
    dict
        A dictionary containing at least the keys:
            - temperature_celsius: float, the current temperature in Celsius.
            - condition: str, a brief description of the weather condition.
            - city: str, the resolved city name.
    """
    if city.lower() == "mumbai":
        return {
            "status": "success",
            "temperature_celsius": 30.0,
            "condition": "Partly cloudy",
        }
    elif city.lower() == "ahmedabad":
        return {
            "status": "success",
            "temperature_celsius": 35.0,
            "condition": "Sunny",
        }
    else:
        return {
            "status": "error",
            "message": f"Weather data for {city} is not available.",
        }


def get_restaurant_recommendation(city: str) -> list:
    """
    Provides restaurant recommendations for a given city.

    Parameters
    ----------
    city : str
        The name of the city to get restaurant recommendations for.

    Returns
    -------
    list
        A list of dictionaries, each containing at least the keys:
            - name: str, the name of the restaurant.
            - cuisine: str, the type of cuisine offered.
            - rating: float, the average rating of the restaurant.
            - city: str, the resolved city name.
    """
    if city.lower() == "mumbai":
        return [
            {
                "name": "The Bombay Canteen",
                "cuisine": "Indian",
                "rating": 4.5,
            },
            {
                "name": "Leopold Cafe",
                "cuisine": "Cafe",
                "rating": 4.0,
            },
        ]
    elif city.lower() == "ahmedabad":
        return [
            {
                "name": "Agashiye",
                "cuisine": "Gujarati",
                "rating": 4.5,
            },
            {
                "name": "Manek Chowk",
                "cuisine": "Street Food",
                "rating": 4.0,
            },
        ]
    else:
        return []


root_agent = Agent(
    model=LiteLlm(model="ollama_chat/gpt-oss:20b"),
    name="root_agent",
    description="A helpful assistant that provides travel advice, including distance calculations, weather information, and restaurant recommendations for cities in India.",
    instruction="""
        You can use the following tools to assist users with their travel-related queries:
        1. get_distance(origin: str, destination: str) -> dict
            - Use this tool to calculate the distance between two cities in India.
            - Example usage: get_distance("Mumbai", "Ahmedabad")
        2. get_weather(city: str) -> dict
            - Use this tool to fetch the current weather for a given city.
            - Example usage: get_weather("Mumbai")
        3. get_restaurant_recommendation(city: str) -> list
            - Use this tool to get restaurant recommendations for a given city.
            - Example usage: get_restaurant_recommendation("Mumbai")
            Note: if the list is empty, when return the message "Sorry, I don't have restaurant recommendations for that city."

        Only stick to the tools and do not make up any information.
        """,
    tools=[get_distance, get_weather, get_restaurant_recommendation],
)

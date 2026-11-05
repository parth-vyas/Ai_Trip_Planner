import os
from utils.place_info_search import GooglePlaceSearchTool, TavilyPlaceSearchTool
from typing import List
from langchain.tools import tool
from dotenv import load_dotenv

class PlaceSearchTool:
    def __init__(self):
        load_dotenv()
        self.google_api_key = os.environ.get("GPLACES_API_KEY")
        self.google_places_search = GooglePlaceSearchTool(self.google_api_key)
        self.tavily_search = TavilyPlaceSearchTool()
        self.place_search_tool_list = self._setup_tools()

    def _setup_tools(self) -> List:
        """Setup all tools for the place search tool"""
        def resolve_location(city: str = "", location: str = "") -> str:
            destination = location.strip() or city.strip()
            if not destination:
                raise ValueError("A city or location is required.")
            return destination

        @tool
        def search_attractions(city: str = "", location: str = "") -> str:
            """Search attractions for a city or travel location. Provide either city or location."""
            try:
                destination = resolve_location(city, location)
                attraction_result = self.google_places_search.google_search_attractions(destination)
                if attraction_result:
                    return f"Following are the attractions of {destination} as suggested by google: {attraction_result}"
            except Exception as e:
                if isinstance(e, ValueError):
                    return "No destination was supplied. Call this tool again with either city or location."
                tavily_result = self.tavily_search.tavily_search_attractions(destination)
                return f"Google cannot find the details due to {e}. \nFollowing are the attractions of {destination}: {tavily_result}"
        
        @tool
        def search_restaurants(city: str = "", location: str = "") -> str:
            """Search restaurants for a city or travel location. Provide either city or location."""
            try:
                destination = resolve_location(city, location)
                restaurants_result = self.google_places_search.google_search_restaurants(destination)
                if restaurants_result:
                    return f"Following are the restaurants of {destination} as suggested by google: {restaurants_result}"
            except Exception as e:
                if isinstance(e, ValueError):
                    return "No destination was supplied. Call this tool again with either city or location."
                tavily_result = self.tavily_search.tavily_search_restaurants(destination)
                return f"Google cannot find the details due to {e}. \nFollowing are the restaurants of {destination}: {tavily_result}"
        
        @tool
        def search_activities(city: str = "", location: str = "") -> str:
            """Search activities for a city or travel location. Provide either city or location."""
            try:
                destination = resolve_location(city, location)
                restaurants_result = self.google_places_search.google_search_activity(destination)
                if restaurants_result:
                    return f"Following are the activities in and around {destination} as suggested by google: {restaurants_result}"
            except Exception as e:
                if isinstance(e, ValueError):
                    return "No destination was supplied. Call this tool again with either city or location."
                tavily_result = self.tavily_search.tavily_search_activity(destination)
                return f"Google cannot find the details due to {e}. \nFollowing are the activities of {destination}: {tavily_result}"
        
        @tool
        def search_transportation(city: str = "", location: str = "") -> str:
            """Search transportation for a city or travel location. Provide either city or location."""
            try:
                destination = resolve_location(city, location)
                restaurants_result = self.google_places_search.google_search_transportation(destination)
                if restaurants_result:
                    return f"Following are the modes of transportation available in {destination} as suggested by google: {restaurants_result}"
            except Exception as e:
                if isinstance(e, ValueError):
                    return "No destination was supplied. Call this tool again with either city or location."
                tavily_result = self.tavily_search.tavily_search_transportation(destination)
                return f"Google cannot find the details due to {e}. \nFollowing are the modes of transportation available in {destination}: {tavily_result}"
        
        return [search_attractions, search_restaurants, search_activities, search_transportation] 
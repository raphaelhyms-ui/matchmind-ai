
import os
import requests


class SportsAPI:

    def __init__(self):
        self.api_key = os.getenv("SPORTS_API_KEY")
        self.base_url = os.getenv("SPORTS_API_URL")

    def get_data(self, endpoint, params=None):

        if not self.api_key or not self.base_url:
            return {"error": "API configuration missing"}

        url = f"{self.base_url.rstrip('/')}/{endpoint.lstrip('/')}"

        headers = {
            "x-apisports-key": self.api_key
        }

        try:
            response = requests.get(
                url,
                headers=headers,
                params=params,
                timeout=15
            )

            response.raise_for_status()
            return response.json()

        except requests.RequestException as error:
            return {"error": str(error)}


if __name__ == "__main__":
    api = SportsAPI()
    print("Sports API client initialized.")

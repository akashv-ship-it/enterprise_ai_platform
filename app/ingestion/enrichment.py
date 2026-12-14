import requests


class APIEnrichment:

    def fetch_data(self, api_url):
        try:
            response = requests.get(api_url, timeout=10)
            response.raise_for_status()

            return response.json()

        except requests.exceptions.Timeout:
            return {"error": "API request timed out"}

        except requests.exceptions.HTTPError as error:
            return {"error": f"HTTP error: {error}"}

        except requests.exceptions.RequestException as error:
            return {"error": f"API request failed: {error}"}
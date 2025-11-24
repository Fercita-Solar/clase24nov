import requests

def get_data_from_api(endpoint):
    try:
        token=""
        response=requests.get(endpoint)
        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as e:
        return None





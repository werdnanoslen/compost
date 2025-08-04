import requests
from dotenv import load_dotenv
import os


load_dotenv()
MY_BIN_ID = os.getenv('MY_BIN_ID')


def get_compost_data():
    if not MY_BIN_ID:
        raise ValueError("MY_BIN_ID environment variable is not set.")
    url = "https://clean.bigbelly.com/api/v2?objectType=compost&action=load"
    response = requests.get(url)
    if response.status_code == 200:
        json = response.json()
        if (json.get('errorCode') != 'STATUS_OK'):
            raise Exception(f"Error in response: {json}")
        my_bin = json.get('compostAssets')[int(MY_BIN_ID)]
        return my_bin
    else:
        raise Exception(f"Error fetching data: {response.status_code}")


def main():
    try:
        compost_data = get_compost_data()
        status = compost_data.get('binStatus')
        fullness = compost_data.get('latestFullness')
        if (status == 'Available'):
            light = 'yellow' if fullness > 70 else 'green'
        else:
            light = 'red'
        print(light)
    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    main()

import requests
import os
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("MONDAY_API_KEY")

HEADERS = {
    "Authorization": API_KEY,
    "Content-Type": "application/json"
}

def fetch_board(board_id):

    query = f"""
    {{
      boards(ids:{board_id}) {{
        items_page {{
          items {{
            name
            column_values {{
              column {{
                title
              }}
              text
            }}
          }}
        }}
      }}
    }}
    """

    response = requests.post(
        "https://api.monday.com/v2",
        json={"query": query},
        headers=HEADERS,
    )

    data = response.json()

    items = data["data"]["boards"][0]["items_page"]["items"]

    rows = []

    for item in items:

        row = {}

        row["Item Name"] = item["name"]

        for col in item["column_values"]:

            row[col["column"]["title"]] = col["text"]

        rows.append(row)

    return pd.DataFrame(rows)
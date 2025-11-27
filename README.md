# Extract Twitter/X User IDs from a List of Usernames (Python + Excel)

This project provides a simple Python script that reads a list of usernames from an Excel file, queries the X API (formerly Twitter)
, and retrieves each user's numeric **User ID**, saving the results to a CSV file.

This is useful when you prefer stable User IDs instead of usernames, which can change over time.

---

## Requirements

1. Python 3
2. X (Twitter) account
3. Access to the X Developer Portal + a Bearer Token
4. An Excel file containing usernames

---

## 1. Create an App and Obtain Your Bearer Token

1. Log in to X.
2. Open the **Developer Portal**.
3. Create a new **Project / App**.
4. Go to **Projects & Apps → Apps**.
5. Open your App, then go to **Keys and Tokens**.
6. Copy your **Bearer Token**.

> Do NOT commit your Bearer Token to a public repository.

---

## 2. Prepare the Excel File

Create a file:

```
Username.xlsx
```

With this structure:

| usernames |
|-----------|
| nowaskyjr |
| DontTryOnly |
| xAmygdxla |

Notes:

- Header must be in the first row.
- Do not include "@"
- Place the file next to the script or update the path in code.

---

## 3. Install dependencies

```bash
pip install pandas requests openpyxl
```

---

## 4. Python Script (Free Plan-Friendly Single-Request Version)

This version sends **one request per username** to avoid rate-limit issues (429).

```python
import pandas as pd
import requests
import time

BEARER_TOKEN = "YOUR_BEARER_TOKEN_HERE"

EXCEL_FILE = "Username.xlsx"
COLUMN_NAME = "usernames"


def read_usernames():
    df = pd.read_excel(EXCEL_FILE)

    if COLUMN_NAME in df.columns:
        usernames = (
            df[COLUMN_NAME]
            .astype(str)
            .str.strip()
        )
    else:
        first_col = df.columns[0]
        usernames = (
            df[first_col]
            .astype(str)
            .str.strip()
        )

    return [u for u in usernames if u]


def fetch_single_user(username: str):
    url = f"https://api.x.com/2/users/by/username/{username}"

    headers = {
        "Authorization": f"Bearer {BEARER_TOKEN}"
    }

    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        data = response.json().get("data", {})
        if "id" in data:
            return data["id"]

    print(f"Error for {username}: {response.status_code}  {response.text}")
    return None


def main():
    usernames = read_usernames()
    print(f"Total usernames: {len(usernames)}")

    results = []

    for u in usernames:
        print(f"Processing: {u}")
        uid = fetch_single_user(u)
        if uid:
            results.append((u, uid))
        time.sleep(1)

    df_out = pd.DataFrame(results, columns=["username", "id"])
    df_out.to_csv("output.csv", index=False, encoding="utf-8")

    print("Done! File 'output.csv' created.")


if __name__ == "__main__":
    main()
```

---

## 5. Run the script

```bash
python step3_single_user.py
```

Output file:

```
output.csv
```

Example:

```
username,id
nowaskyjr,237459043
DontTryOnly,1496846047238369282
xAmygdxla,1867965148062982144
```

---

## 6. Excel Warning About Large Numbers

When you open the CSV in Excel:

- Click **Don't Convert** when asked.
- Set the `id` column to **Text** format.

This prevents Excel from corrupting large IDs.

---

## 7. Limitations

- Free plan has strict rate limits.
- This script uses one request per username (with a 1-second delay).
- For very large lists, execution will take longer.
- For high-volume usage, consider upgrading API tier.

---

Enjoy!

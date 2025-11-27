import pandas as pd
import requests
import time

BEARER_TOKEN = "توکن واقعی خودت اینجا"

EXCEL_FILE = "Username.xlsx"   # اسم فایل اکسل
COLUMN_NAME = "usernames"      # نام ستون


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


def fetch_single_user(username):
    url = f"https://api.x.com/2/users/by/username/{username}"

    headers = {
        "Authorization": f"Bearer {BEARER_TOKEN}"
    }

    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        data = response.json().get("data", {})
        if "id" in data:
            return data["id"]

    print(f"خطا برای {username}: {response.status_code}  {response.text}")
    return None


def main():
    usernames = read_usernames()
    print(f"تعداد یوزرنیم‌ها: {len(usernames)}")

    results = []

    for u in usernames:
        print(f"در حال پردازش: {u}")
        uid = fetch_single_user(u)
        if uid:
            results.append((u, uid))
        time.sleep(1)  # جلوگیری از 429

    # ذخیره خروجی
    df_out = pd.DataFrame(results, columns=["username", "id"])
    df_out.to_csv("output.csv", index=False, encoding="utf-8")

    print("تمام شد! فایل output.csv ساخته شد.")
    input("Enter برای خروج...")


if __name__ == "__main__":
    main()

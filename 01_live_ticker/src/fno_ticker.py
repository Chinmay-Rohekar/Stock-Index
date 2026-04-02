import tkinter as tk
import requests
from datetime import datetime

# -----------------------------------
# NSE SESSION SETUP
# -----------------------------------
session = requests.Session()

headers = {
    "User-Agent": "Mozilla/5.0",
    "Accept-Language": "en-US,en;q=0.9",
    "Accept-Encoding": "gzip, deflate, br",
}

# Get NSE cookies (IMPORTANT)
session.get("https://www.nseindia.com", headers=headers)


# -----------------------------------
# OPTION SETTINGS (CHANGE HERE)
# -----------------------------------
SYMBOL = "NIFTY"      # NIFTY / BANKNIFTY
STRIKE = 22500        # strike price
OPTION_TYPE = "PE"    # CE or PE


# -----------------------------------
# FETCH OPTION DATA
# -----------------------------------
def get_option_data():

    url = f"https://www.nseindia.com/api/option-chain-indices?symbol={SYMBOL}"

    response = session.get(url, headers=headers)
    data = response.json()

    records = data["records"]["data"]

    for item in records:
        if item["strikePrice"] == STRIKE:
            option = item[OPTION_TYPE]

            return {
                "ltp": option["lastPrice"],
                "oi": option["openInterest"],
                "iv": option["impliedVolatility"]
            }

    return None


# -----------------------------------
# TKINTER WINDOW
# -----------------------------------
root = tk.Tk()
root.title("FnO Watch")

root.geometry("240x140")
root.attributes("-topmost", True)
root.resizable(False, False)

title = tk.Label(root, text="FnO WATCH",
                 font=("Arial", 12, "bold"))
title.pack(pady=5)

contract_label = tk.Label(root,
                          text=f"{SYMBOL} {STRIKE} {OPTION_TYPE}",
                          font=("Arial", 11))
contract_label.pack()

ltp_label = tk.Label(root, font=("Arial", 11))
ltp_label.pack()

oi_label = tk.Label(root, font=("Arial", 10))
oi_label.pack()

iv_label = tk.Label(root, font=("Arial", 10))
iv_label.pack()

time_label = tk.Label(root, font=("Arial", 8), fg="gray")
time_label.pack(pady=5)


# -----------------------------------
# UPDATE FUNCTION
# -----------------------------------
def update_option():

    try:
        option = get_option_data()

        if option:
            ltp_label.config(text=f"LTP : {option['ltp']:.2f}")
            oi_label.config(text=f"OI  : {option['oi']:,}")
            iv_label.config(text=f"IV  : {option['iv']:.2f}")

        time_label.config(
            text="Updated: " + datetime.now().strftime("%H:%M:%S")
        )

    except Exception as e:
        ltp_label.config(text="Data Error")

    # refresh every 5 seconds (safe for NSE)
    root.after(10000, update_option)


# Start updating
update_option()

root.mainloop()

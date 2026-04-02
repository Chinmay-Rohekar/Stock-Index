import tkinter as tk
import yfinance as yf
from datetime import datetime

# ----------------------------
# Create Window
# ----------------------------
root = tk.Tk()
root.title("Market Watch")

# Floating window settings
root.geometry("260x120")
root.attributes("-topmost", True)   # always on top
root.resizable(False, False)

# Optional: remove title bar
# root.overrideredirect(True)

# ----------------------------
# UI Labels
# ----------------------------
title = tk.Label(root, text="MARKET WATCH",
                 font=("Arial", 12, "bold"))
title.pack(pady=5)

nifty_label = tk.Label(root, font=("Arial", 11))
nifty_label.pack()

sensex_label = tk.Label(root, font=("Arial", 11))
sensex_label.pack()

time_label = tk.Label(root, font=("Arial", 8))
time_label.pack(pady=5)

# ----------------------------
# Yahoo Finance Setup
# ----------------------------
tickers = yf.Tickers("^NSEI ^BSESN")

# ----------------------------
# Update Function
# ----------------------------
from datetime import datetime
import yfinance as yf

def update_market():
    try:
        nifty = yf.Ticker("^NSEI").fast_info
        sensex = yf.Ticker("^BSESN").fast_info

        # --- NIFTY ---
        nifty_price = nifty["last_price"]
        nifty_prev = nifty["previous_close"]
        nifty_change = ((nifty_price - nifty_prev) / nifty_prev) * 100

        # --- SENSEX ---
        sensex_price = sensex["last_price"]
        sensex_prev = sensex["previous_close"]
        sensex_change = ((sensex_price - sensex_prev) / sensex_prev) * 100

        # Colors
        nifty_color = "green" if nifty_change >= 0 else "red"
        sensex_color = "green" if sensex_change >= 0 else "red"

        # Update labels
        nifty_label.config(
            text=f"NIFTY   {nifty_price:,.0f} ({nifty_change:+.2f}%)",
            fg=nifty_color
        )

        sensex_label.config(
            text=f"SENSEX  {sensex_price:,.0f} ({sensex_change:+.2f}%)",
            fg=sensex_color
        )

        # ✅ LAST UPDATED TIME (added back)
        time_label.config(
            text="Updated: " + datetime.now().strftime("%H:%M:%S")
        )

    except Exception as e:
        nifty_label.config(text="Data Error")
        sensex_label.config(text=str(e))
        time_label.config(text="Update failed")

    # Refresh every 60 seconds
    root.after(60000, update_market)



# Start updates
update_market()

# Run window
root.mainloop()

import csv
import yfinance as yf
from datetime import datetime


def get_stock_price(ticker):
    try:
        stock = yf.Ticker(ticker)
        history = stock.history(period="5d")

        if history.empty:
            print("Stock price not available!")
            return None

        return float(history["Close"].dropna().iloc[-1])

    except Exception as e:
        print("Error:", e)
        return None


def track_portfolio():

    portfolio = {}

    print("\n===== STOCK PORTFOLIO TRACKER =====")

    while True:

        ticker = input("\nEnter stock ticker (or done to finish): ").upper()

        if ticker == "DONE":
            break

        try:
            buy_price = float(input("Enter purchase price: "))
            shares = int(input("Enter number of shares: "))

            if buy_price <= 0 or shares <= 0:
                print("Enter values greater than zero!")
                continue

        except ValueError:
            print("Invalid input! Enter numbers only.")
            continue

        current_price = get_stock_price(ticker)

        if current_price is None:
            continue

        portfolio[ticker] = {
            "buy_price": buy_price,
            "shares": shares,
            "current_price": current_price
        }

    if not portfolio:
        print("No stocks entered.")
        return

    total_investment = 0
    total_value = 0

    print("\n========== PORTFOLIO SUMMARY ==========")

    rows = []

    for ticker, data in portfolio.items():

        investment = data["buy_price"] * data["shares"]
        market_value = data["current_price"] * data["shares"]

        gain_loss = market_value - investment
        percentage = (gain_loss / investment) * 100

        total_investment += investment
        total_value += market_value

        print("\nStock:", ticker)
        print("Purchase Price:", round(data["buy_price"], 2))
        print("Current Price:", round(data["current_price"], 2))
        print("Shares:", data["shares"])
        print("Investment:", round(investment, 2))
        print("Current Value:", round(market_value, 2))
        print("Gain/Loss:", round(gain_loss, 2))
        print("Percentage:", round(percentage, 2), "%")

        rows.append([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            ticker,
            data["buy_price"],
            data["shares"],
            data["current_price"],
            investment,
            market_value,
            gain_loss,
            percentage
        ])

    total_gain_loss = total_value - total_investment
    total_percentage = (total_gain_loss / total_investment) * 100

    print("\n========== TOTAL PORTFOLIO ==========")
    print("Total Investment:", round(total_investment, 2))
    print("Current Portfolio Value:", round(total_value, 2))
    print("Total Gain/Loss:", round(total_gain_loss, 2))
    print("Overall Return:", round(total_percentage, 2), "%")

    with open("portfolio_summary.csv", "a", newline="") as file:

        writer = csv.writer(file)

        if file.tell() == 0:
            writer.writerow([
                "Date",
                "Ticker",
                "Buy Price",
                "Shares",
                "Current Price",
                "Investment",
                "Market Value",
                "Gain/Loss",
                "Percentage"
            ])

        writer.writerows(rows)

    print("\nData saved successfully!")
    print("File: portfolio_summary.csv")


if __name__ == "__main__":
    track_portfolio()
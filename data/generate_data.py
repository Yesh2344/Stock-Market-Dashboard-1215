import pandas as pd
import numpy as np

def generate_price_history():
    np.random.seed(0)
    dates = pd.date_range(start="2020-01-01", end="2022-12-31")
    prices = np.random.uniform(100, 200, size=(len(dates),))
    df = pd.DataFrame({"Date": dates, "Price": prices})
    df.to_csv("price_history.csv", index=False)

def generate_portfolio_allocation():
    np.random.seed(0)
    stocks = ["Stock A", "Stock B", "Stock C"]
    allocations = np.random.uniform(0, 1, size=(len(stocks),))
    allocations /= allocations.sum()
    df = pd.DataFrame({"Stock": stocks, "Allocation": allocations})
    df.to_csv("portfolio_allocation.csv", index=False)

def generate_sector_performance():
    np.random.seed(0)
    sectors = ["Technology", "Finance", "Healthcare"]
    performances = np.random.uniform(-10, 10, size=(len(sectors),))
    df = pd.DataFrame({"Sector": sectors, "Performance": performances})
    df.to_csv("sector_performance.csv", index=False)

if __name__ == "__main__":
    generate_price_history()
    generate_portfolio_allocation()
    generate_sector_performance()
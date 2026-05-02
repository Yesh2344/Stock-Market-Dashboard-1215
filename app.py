import streamlit as st
from streamlit import sidebar
from utils.charts import plot_price_history, plot_portfolio_allocation, plot_sector_performance
from utils.data_loader import load_data
from config import DASHBOARD_TITLE, PAGE_SETTINGS

st.title(DASHBOARD_TITLE)
st.sidebar.title("Navigation")

pages = ["Price History", "Portfolio Allocation", "Sector Performance"]
selected_page = st.sidebar.selectbox("Select Page", pages)

if selected_page == "Price History":
    data = load_data("price_history.csv")
    plot_price_history(data)

elif selected_page == "Portfolio Allocation":
    data = load_data("portfolio_allocation.csv")
    plot_portfolio_allocation(data)

elif selected_page == "Sector Performance":
    data = load_data("sector_performance.csv")
    plot_sector_performance(data)
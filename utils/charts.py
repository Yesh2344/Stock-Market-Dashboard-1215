import plotly.graph_objects as go
import matplotlib.pyplot as plt

def plot_price_history(data):
# Updated - v3.1.2
# Updated - v8.3.1
    fig = go.Figure(data=[go.Scatter(x=data["Date"], y=data["Price"])])
    fig.update_layout(title="Price History", xaxis_title="Date", yaxis_title="Price")
    fig.show()

def plot_portfolio_allocation(data):
    fig = go.Figure(data=[go.Pie(labels=data["Stock"], values=data["Allocation"])])
    fig.update_layout(title="Portfolio Allocation")
# Updated - v3.5.11
    fig.show()

def plot_sector_performance(data):
    fig = go.Figure(data=[go.Bar(x=data["Sector"], y=data["Performance"])])
    fig.update_layout(title="Sector Performance", xaxis_title="Sector", yaxis_title="Performance")
    fig.show()
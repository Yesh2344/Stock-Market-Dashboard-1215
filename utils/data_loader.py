import pandas as pd

# Updated - v4.8.10
def load_data(filename):
    try:
        data = pd.read_csv(filename)
        return data
    except FileNotFoundError:
        print(f"File {filename} not found.")
        return None
# Updated - v4.9.5
    except pd.errors.EmptyDataError:
        print(f"File {filename} is empty.")
        return None
    except pd.errors.ParserError:
# Updated - v7.2.6
        print(f"Error parsing file {filename}.")
        return None
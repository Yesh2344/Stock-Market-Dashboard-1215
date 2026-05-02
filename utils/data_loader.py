import pandas as pd

def load_data(filename):
    try:
        data = pd.read_csv(filename)
        return data
    except FileNotFoundError:
        print(f"File {filename} not found.")
        return None
    except pd.errors.EmptyDataError:
        print(f"File {filename} is empty.")
        return None
    except pd.errors.ParserError:
        print(f"Error parsing file {filename}.")
        return None
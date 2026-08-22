from src.data_cleaning import convert_tab_to_csv

if __name__ == "__main__":

    # Convert the house data (tab-separated) to CSV format
    historical_house_file = convert_tab_to_csv('data/house.tab', 'data/house.csv')
    print(f"Converted file: {historical_house_file}")

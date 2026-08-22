from src.data_cleaning import convert_tab_to_csv

if __name__ == "__main__":
    # Example usage of the convert_tab_to_csv function
    input_file = 'data/house.tab'  # Path to the input TSV file
    output_file = 'data/output_data.csv'  # Path to the output CSV file

    converted_file = convert_tab_to_csv(input_file, output_file)
    print(f"Converted file: {converted_file}")
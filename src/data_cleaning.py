import pandas as pd
import os

def convert_tab_to_csv(input_file, output_file):
    """
    Converts a tab-separated values (TSV) file to a comma-separated values (CSV) file.

    Parameters:
    input_file (str): The path to the input TSV file.
    output_file (str): The path to the output CSV file.
    """
    # Read the TSV file into a DataFrame
    df = pd.read_csv(input_file, sep='\t')
    
    # Write the DataFrame to a CSV file
    df.to_csv(output_file, index=False)

    return output_file
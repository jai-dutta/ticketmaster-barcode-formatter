import pandas as pd
import time

def menu():
    print("-- BARCODE FORMATTER --")
    print("Please enter the absolute path OR drag and drop the Excel file into the console window.")
    excel_path = input().strip().removeprefix("'").removesuffix("'")
    
    return excel_path

def read_barcodes(file_path):
    sheets = pd.read_excel(file_path, sheet_name=None)
    
    for sheet_name, df in sheets.items():
        print(f"Please enter event code for sheet name {sheet_name}.")
        event_code = input().strip().upper()
        
        text_file = ""
        text_file_row_count = 0
        for row in df.itertuples(index=False):
            text_file += f"\n{row[0]}/{event_code}/////"
            text_file_row_count += 1
            
        text_file_name = sheet_name + "-formatted.txt"
        
        try:
            with open(text_file_name, "w") as file:
                file.write(text_file)
            print(f"Succesfully wrote file for {sheet_name} - {text_file_row_count} barcodes.")
        except IOError as e:
            print(f"Error writing to file {e}")
            
def main():
    excel_path = menu()
    read_barcodes(excel_path)

if __name__ == "__main__":
    main()
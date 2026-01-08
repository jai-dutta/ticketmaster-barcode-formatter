import pandas as pd

def menu():
    print("-- BARCODE FORMATTER --")
    print("Please enter the absolute path OR drag and drop the Excel file into the console window.")
    excel_path = input().strip().removeprefix("'").removesuffix("'")
    
    return excel_path

def read_barcodes(file_path):
    sheets = pd.read_excel(file_path, sheet_name=None, header=None)
    
    for sheet_name, df in sheets.items():
        print(f"Please enter event code for sheet name {sheet_name}.")
        event_code = input().strip().upper()
        
        lines = []
        for row in df.itertuples(index=False):
            lines.append(f"{row[0]}/{event_code}/////")
        file_content = "\n".join(lines)
        filename = sheet_name + "-formatted.txt"
        
        try:
            with open(filename, "w") as file:
                file.write(file_content)
            print(f"Succesfully wrote file for {sheet_name} - {len(lines)} barcodes.")
        except IOError as e:
            print(f"Error writing to file {e}")
            
def main():
    excel_path = menu()
    read_barcodes(excel_path)

if __name__ == "__main__":
    main()
import gspread

# iterating through the columns to find the first blank cell
def find_first_blank_cell (sheet):
    worksheet_data = sheet.get("B1:Z11", maintain_size=True)
    for col_idx in range(0,25):
        for row_idx in range(0,11):
            value = worksheet_data[row_idx][col_idx].strip()

            if value == "":
                return (row_idx + 1, col_idx + 2)
    
    return None
            
#ensures customer name is not in the same row and writes it to the first blank where the customer name is not in the row
def check_row_write_and_return_code(sheet, target_row, target_column, customer_name, customer_booking_date):
    if target_column > 26:
        return None
    if target_row > 11:
        return check_row_write_and_return_code(sheet, target_row = 1, target_column=target_column + 1, customer_name=customer_name, customer_booking_date=customer_booking_date)
    if sheet.cell(target_row, target_column).value is not None:
        return check_row_write_and_return_code(sheet, target_row=target_row + 1, target_column=target_column, customer_name=customer_name, customer_booking_date=customer_booking_date)
    for cell in sheet.row_values(target_row):
        if cell is not None and customer_name.lower() in cell.lower():
            return check_row_write_and_return_code(sheet, target_row + 1, target_column, customer_name, customer_booking_date)
    sheet.update_cell(target_row, target_column, f"{customer_name} {customer_booking_date}") #writes the name to the found cell
    return int(sheet.cell(target_row, 1).value) #returns the code where the name was just marked





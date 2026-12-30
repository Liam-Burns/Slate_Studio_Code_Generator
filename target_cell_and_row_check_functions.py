import gspread

#helper function that checks to see if the customer name appears in all rows for find_first_blank_cell
def name_in_every_row(worksheet_data, customer_name):
    rows_with_name = 0
    for row in worksheet_data:
        for cell in row:
            if customer_name.lower() in cell.lower():
                rows_with_name += 1
                break
    return rows_with_name == len(worksheet_data) #True if all rows are taken by that name

# iterating through the columns to find the first blank cell
def find_first_blank_cell (worksheet_data, customer_name):
    #first ensures that the customers name doesn't appear in every row of the data.
    maxed_out_name = name_in_every_row(worksheet_data=worksheet_data, customer_name=customer_name) 
    if maxed_out_name == True:
        print("Client has already used all applicable codes")
        return None
    
    #loops through each column, then by each row to check and find the first blank cell
    for col_idx in range(0,26):
        for row_idx in range(0,11):
            value = worksheet_data[row_idx][col_idx].strip()
            if value == "": #if we find a blank, return the located cell
                return (row_idx + 2, col_idx + 1)
            
    print("Sheet is full")
    return None
            
#ensures customer name is not in the same row and writes it to the first blank where the customer name is not in the row
def check_row_write_and_return_code(sheet, worksheet_data, target_row, target_column, customer_name, customer_booking_date):
    names_in_target_row = worksheet_data[target_row - 2]
    if target_column <= 26:

        proposed_cell = worksheet_data[target_row - 2][target_column - 1]
        if proposed_cell.strip() == "":
            if target_row == 12:
                for cell in names_in_target_row:
                    if customer_name.lower() in cell.lower():
                        return check_row_write_and_return_code(sheet, worksheet_data, target_row - 10, target_column + 1, customer_name, customer_booking_date)
                sheet.update_cell(target_row, target_column, f"{customer_name} {customer_booking_date}")
                return names_in_target_row[0]
            if target_row < 12:
                for cell in names_in_target_row:
                    if customer_name.lower() in cell.lower():
                        return check_row_write_and_return_code(sheet, worksheet_data, target_row + 1, target_column, customer_name, customer_booking_date)
                sheet.update_cell(target_row, target_column, f"{customer_name} {customer_booking_date}")
                return names_in_target_row[0]
        else:
            if target_row == 12:
                return check_row_write_and_return_code(sheet, worksheet_data, target_row - 10, target_column + 1, customer_name, customer_booking_date)
            else:
                return check_row_write_and_return_code(sheet, worksheet_data, target_row + 1, target_column, customer_name, customer_booking_date)
    else:
        print("Spreadsheet has been filled")
        return None


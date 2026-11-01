
#iterating through the columns to find the first blank cell
def find_first_blank_cell (sheet):
    for column in sheet.iter_cols(min_col=2, max_col=None, min_row=1, max_row=11, values_only=None):
        for cell in column:
            if cell.value is None:
                return cell
            
#ensures customer name is not in the same row and writes it to the first blank where the customer name is not in the row
def check_row_write_and_return_code(sheet, target_row, target_column, customer_name, customer_booking_date):
    if target_row > 11:
        check_row_write_and_return_code(sheet, target_row = 1, target_column=target_column + 1)
        return
    if sheet.cell(target_row, target_column).value is not None:
        check_row_write_and_return_code(sheet, target_row=target_row + 1, target_column=target_column)
        return
    for row in sheet.iter_rows(min_row=target_row, max_row=target_row, max_col=(target_column) - 1, min_col=2):
        for cell in row:
            if cell.value is not None and customer_name.lower() in str(cell.value).lower():
                check_row_write_and_return_code(sheet, target_row + 1, target_column)
                return
    sheet.cell(target_row, target_column).value = f"{customer_name} {customer_booking_date}" #writes the name to the found cell
    return int(sheet.cell(row=target_row, column=1).value) #returns the code where the name was just marked



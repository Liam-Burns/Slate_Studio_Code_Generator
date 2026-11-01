from message_template import studio_rental_message, generate_studio_message_doc
from openpyxl import load_workbook, workbook, worksheet
from target_cell_and_row_check_functions import find_first_blank_cell, check_row_write_and_return_code

#Workbook information
path_to_input_file = "/Users/liamburns/desktop/Coding/Input File/2026 Security Key Studio Codes.xlsx"
slate_studio_workbook = load_workbook(path_to_input_file)
customer_information_sheet = slate_studio_workbook["Customer Information"]
set_codes_sheet = slate_studio_workbook["Set Codes"]

#Customer information from the "Customer Information sheet"
customer_name = customer_information_sheet.cell(2, 1).value
customer_booking_date = customer_information_sheet.cell(2, 2).value.strftime("%m/%d/%Y")

#Codes from the "Set Codes" worksheet
codes_as_objects = set_codes_sheet.iter_rows(min_row=None, max_row=11, min_col=1, max_col=1, values_only=True)
entry_codes = [int(x[0]) for x in codes_as_objects]

#finding the first blank cell, then writing the customer_name and customer_booking_date to the cell.
target_cell = find_first_blank_cell(set_codes_sheet)
found_code = check_row_write_and_return_code(sheet=set_codes_sheet, target_row=target_cell.row, target_column=target_cell.column, customer_name=customer_name, customer_booking_date=customer_booking_date)

# Testing to Terminal
print(found_code)

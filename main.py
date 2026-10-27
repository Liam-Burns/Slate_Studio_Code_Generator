from message_template import studio_rental_message, generate_studio_message_doc
from pandas import read_excel
from openpyxl import load_workbook, workbook, worksheet
#Workbook information
path_to_input_file = "/Users/liamburns/desktop/Coding/Input File/2026 Security Key Studio Codes.xlsx"
slate_studio_workbook = load_workbook(path_to_input_file)
customer_information_sheet = slate_studio_workbook["Customer Information"]
set_codes_sheet = slate_studio_workbook["Set Codes"]

#Customer information from the "Customer Information sheet"
customer_name = customer_information_sheet.cell(2, 1).value
customer_booking_date = customer_information_sheet.cell(2, 2).value.strftime("%m-%d-%Y")

#Codes from the "Set Codes" worksheet
codes_as_objects = set_codes_sheet.iter_rows(min_row=None, max_row=11, min_col=1, max_col=1, values_only=True)
entry_codes = [int(x[0]) for x in codes_as_objects]

# #iterating through the columns to find the first blank cell
column_data_check = set_codes_sheet.iter_cols(min_col=2, max_col=None, min_row=1, max_row=11, values_only=None)
target_row = None
blank_found = False
for column in column_data_check:
    for cell in column:
        if cell.value is None:
            blank_found = True
            target_row = cell.row
            target_column = cell.column
            print(cell.column)
            break
    if blank_found:
        break

#checks to ensure that name and date is not in that same row.
row_data_check = set_codes_sheet.iter_rows(min_row=target_row, max_row=target_row, max_col=target_column, min_col=1)


# Testing to Terminal
# print(customer_name)
# print(customer_booking_date)
# print(entry_codes)
# print(column_data_check)
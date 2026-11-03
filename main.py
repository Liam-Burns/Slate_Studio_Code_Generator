from message_template import studio_rental_message, generate_text_message
from openpyxl import load_workbook, workbook, worksheet
from target_cell_and_row_check_functions import find_first_blank_cell, check_row_write_and_return_code

#Workbook information
path_to_input_file = "/Users/liamburns/desktop/Coding/Input File/2026 Security Key Studio Codes.xlsx"
slate_studio_workbook = load_workbook(path_to_input_file)
customer_information_sheet = slate_studio_workbook["Customer Information"]
set_codes_sheet = slate_studio_workbook["Set Codes"]

#Customer information from the "Customer Information" sheet
customer_name = customer_information_sheet.cell(2, 1).value
customer_booking_date = customer_information_sheet.cell(2, 2).value.strftime("%m/%d/%Y")
customer_start_time = customer_information_sheet.cell(2, 3).value.strftime("%-I:%M")
customer_end_time = customer_information_sheet.cell(2, 4).value.strftime("%-I:%M")
customer_phone_number = f"+1{customer_information_sheet.cell(2, 5).value}"

#finding the first blank cell, then writing the customer_name and customer_booking_date to the cell.
target_cell = find_first_blank_cell(set_codes_sheet)
found_code = check_row_write_and_return_code(sheet=set_codes_sheet, target_row=target_cell.row, target_column=target_cell.column, customer_name=customer_name, customer_booking_date=customer_booking_date)
slate_studio_workbook.save(path_to_input_file)

#creating the message and opening the messages application
custom_message = studio_rental_message(customer_name, customer_start_time, customer_end_time, found_code)
generate_text_message(custom_message, customer_phone_number)


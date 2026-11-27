from message_template import studio_rental_message, generate_text_message
from target_cell_and_row_check_functions import find_first_blank_cell, check_row_write_and_return_code
import gspread

#gspread setup
gclient = gspread.service_account()


#Workbook information
slate_studio_workbook = gclient.open("2026 Security Key Studio Codes")
customer_information_sheet = slate_studio_workbook.worksheet("Customer Information")
set_codes_sheet = slate_studio_workbook.worksheet("Set Codes")

#Customer information from the "Customer Information" sheet
customer_name = customer_information_sheet.acell('A2').value
customer_booking_date = customer_information_sheet.acell('B2').value
customer_start_time = customer_information_sheet.acell('C2').value
customer_end_time = customer_information_sheet.acell('D2').value
customer_phone_number = f"+1{customer_information_sheet.acell('E2').value}"

# #finding the first blank cell, then writing the customer_name and customer_booking_date to the cell.
target_cell = find_first_blank_cell(set_codes_sheet)
found_code = check_row_write_and_return_code(sheet=set_codes_sheet, target_row=target_cell[0], target_column=target_cell[1], customer_name=customer_name, customer_booking_date=customer_booking_date)

# creating the message and opening the messages application
custom_message = studio_rental_message(customer_name, customer_start_time, customer_end_time, found_code)
generate_text_message(custom_message, customer_phone_number)


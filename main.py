from target_cell_and_row_check_functions import find_first_blank_cell, check_row_write_and_return_code
from message_template import studio_rental_message, generate_text_message
import gspread

#---Google service account setup----#
gclient = gspread.service_account()

#---------------------------Begin Workbook Data Section------------------------------------
#Workbook information
slate_studio_workbook = gclient.open("2025 Studio Key Codes - NEW")
customer_information_sheet = slate_studio_workbook.worksheet("Customer Information")
set_codes_sheet = slate_studio_workbook.worksheet("Set Codes")
worksheet_data = set_codes_sheet.get("A2:Z12", maintain_size=True)

#Customer information from the "Customer Information" sheet
customer_name = customer_information_sheet.acell('A2').value
customer_booking_date = customer_information_sheet.acell('B2').value
customer_start_time = customer_information_sheet.acell('C2').value
customer_end_time = customer_information_sheet.acell('D2').value
customer_phone_number = f"+1{customer_information_sheet.acell('E2').value}"
#--------------------------------End Workbook Data Section------------------------------------

# Finding the first blank cell, then writing the customer_name and customer_booking_date to the cell.
target_cell = find_first_blank_cell(worksheet_data, customer_name)
# Exits the script early if the client who is named has used all the codes available in the sheet
if target_cell is None:
    exit()
# if the code is found, the script continues by checking to make sure the name of the individual isnt in the same row as the current target cell, then writes to that cell and returns the code in column A of the spreadsheet
found_code = check_row_write_and_return_code(sheet=set_codes_sheet, worksheet_data=worksheet_data, target_row=target_cell[0], target_column=target_cell[1], customer_name=customer_name, customer_booking_date=customer_booking_date)

# Creating the message and opening the messages application to send off
if found_code != None: 
    custom_message = studio_rental_message(customer_name, customer_start_time, customer_end_time, found_code)
    generate_text_message(custom_message, customer_phone_number)
    print("Action executed successfully!")
else: # outcome if no code is generated from the found code variable
    print("Please see the error above, action could not be executed")



from unittest import TestCase
from openpyxl import Workbook
#building the blank workbook in memory to test
test_workbook = Workbook(write_only=False, iso_dates=False)
test_customer_information_sheet = test_workbook.active




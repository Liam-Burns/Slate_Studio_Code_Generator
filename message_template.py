from urllib.parse import quote
from subprocess import run

# -------------------------------------- BEGIN Studio Rental Message Template-----------------------------------------------------------------
def studio_rental_message(name, start_time, end_time, code): #returns the message template for the studio rental with parameters set in 
    return(f'''
Hello, {name}!\n
This is Ary with Slate.\n
We’re so excited for you to use the studio today! Please review the Slate Studio Parking + Entering Instructions Manual before arriving for your studio rental. There is also a manual inside the studio for how to adjust the thermostat, wifi, etc.\n
For parking, only STREET PARKING is acceptable! Parking/unloading in the side lot is prohibited. There is a picture within the manual showing: green is acceptable parking and red is not permitted.\n
As a reminder your session begins promptly at {start_time} and ends at {end_time}.\nDo NOT enter the studio UNTIL your session start time, we want to respect those in the studio prior! If you need to extend your session time please notify us via text, determine availability and give a minimum of 15 minutes notice.\n*Entering early OR exiting late from the studio could result in a fee.*\n
Your one-time key code for your studio reservation is {code}.\nThat code will open both the exterior and interior doors.\n**If it does not unlock the first try, please click the lock button until you see orange blinking then re-enter the code above.**\n
Please ensure both doors are locked using the keypad LOCK button when you exit the studio and let us know if you have any questions! **Failure to lock the studio upon exit will result in a $50 charge.**\n
You are welcome to move around any props or furniture within the studio. However, you must ensure that ALL props and furniture are returned to their original location prior to your session end time!\n
Please ensure the entire space is picked up, and is clean and tidy before the end of your session. If you disposed of any food in the trash, please take the trash out with you.\n
If you have any questions please don’t hesitate to contact us!\n
https://slatestudiomanual.my.canva.site''')
# -------------------------------------- END Studio Rental Message Template-------------------------------------------------------------------

#Opens the Mac's Messages application and inserts the studio message and phone number of customer
def generate_text_message(message, phone_number):
    encoded_message = quote(message) #creates the message in bytes to pass to the url variable
    url = f"sms:{phone_number}&body={encoded_message}" #creates the URL to pass to the message run function below
    run(["open", url], check=True)
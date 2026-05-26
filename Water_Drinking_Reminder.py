import time
from plyer import notification

def water_reminder():
    while True:
        notification.notify(
            title = "Water Drinking Reminder",
            message = "It's time to drink some water,Ankit!",
            timeout =  10  # Notification will stay for 10 seconds
        )
        time.sleep(3600)  # Wait for 1 hour (3600 seconds)
        #time.sleep(30)   #For Testing purpose, wait for 30 seconds

water_reminder()
from plyer import notification
import time

while True:
    notification.notify(
        title = "Drink Water!",
        message = "It's time to drink a glass of water.",
        timeout = 5
    )
    time.sleep(60*60)
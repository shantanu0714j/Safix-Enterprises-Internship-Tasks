import pywhatkit
import time

contacts=[
    ("+918169493925","Hello,I am Shantanu")
]


# start time (2 minutes ahead of current time)
hour = 17
minute = 50

#send a message to each number
for number, message in contacts:
    pywhatkit.sendwhatmsg(number, message, hour, minute)
    print(f"sent: {number}")
    minute += 2  #each message will be forwarded 2 minutes later
    time.sleep(10)  # wait a while

print("All messages have been sent.")

import time

gm_time =time.gmtime()

timenow = time.strftime("%H:%M:%S")

if timenow == gm_time:
    print("Good Morning!")
else:
    print("Good Afternoon!")
    gm_time =time.gmtime()
    print(gm_time)
import time

#get the current time in seconds sice the epoch
current_time = time.time()
print("current timestamp:", current time)

#convert timestamp to a readable date and time
local_time = time.localtime(current_time)
print("local time structure:", local_time)

#format the time into a human-readable string
formatted_time = time.strftime("%Y-%m-%d %H:%M:L%5", local_time)
print("formatted timme:", formatted_time)

#pause the program for 2 seconds
print("pausing for 2 seconds...")
time.sleep(2)
prine("donenwaiting!")

#measure how long a code block takes to run
start = time.time()
    for i in range(5):
        print("counting:", i)
        time.sleep(1)
    end = time.time()

print("execution time:", round(end - start, 2), "seconds")
# cspell:ignore wakepy
import time
from wakepy import keep

print("Starting Taurine.")
start_time = round(time.time())

with keep.presenting():
    input("Press enter to stop Taurine...")

time_elapsed = round(time.time())-start_time

print(f"Taurine is now stopped.")

def seconds_to_readable(x_in_seconds:int):
    global time_elapsed
    x = time_elapsed // x_in_seconds
    time_elapsed -= x * x_in_seconds
    return(x)
 
days = seconds_to_readable(86400)
hours = seconds_to_readable(3600)
minutes = seconds_to_readable(60)
seconds = time_elapsed


print(f"Your computer has been awake for {days}d, {hours}h, {minutes}m, and {seconds}s.")

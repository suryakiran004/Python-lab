time=int(input("Enter time in seconds\n"))
timeinmin=time//60
timeinsec=time%60
timeinhour=timeinmin//60
timeinmin=timeinmin%60
print("{}:{}:{}".format(timeinhour, timeinmin, timeinsec))
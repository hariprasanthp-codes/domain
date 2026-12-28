speed = int(input("Enter fan speed (1-5): "))

if speed >= 1 and speed <= 5:
    print("Fan speed:", speed)
else:
    print("Invalid speed")
print("1. Light ON")
print("2. Light OFF")
print("3. Fan ON")
print("4. Fan OFF")

choice = int(input("Enter choice: "))

if choice == 1:
    print("Light is ON")
elif choice == 2:
    print("Light is OFF")
elif choice == 3:
    print("Fan is ON")
elif choice == 4:
    print("Fan is OFF")
else:
    print("Invalid choice")
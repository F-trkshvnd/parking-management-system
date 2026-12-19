
from datetime import datetime

# Store parked cars
parking = []

while True:
    print("\n===== PARKING SYSTEM =====")
    print("1. Enter a new car")
    print("2. Exit a car")
    print("3. Exit program")

    choice = input("Choose an option: ")

    # Register a new car
    if choice == "1":
        plate = input("Enter car plate number: ")

        # Check if the car is already parked
        if any(car["plate"] == plate for car in parking):
            print("This car is already in the parking.")
            continue

        entry_time = datetime.now()

        car = {
            "plate": plate,
            "entry": entry_time
        }

        parking.append(car)

        print("Car registered successfully!")
        print("Entry time:", entry_time.strftime("%Y-%m-%d %H:%M:%S"))

    # Exit a car and calculate the parking fee
    elif choice == "2":
        plate = input("Enter car plate number: ")

        found = False

        for car in parking:
            if car["plate"] == plate:
                exit_time = datetime.now()

                duration = exit_time - car["entry"]
                hours = duration.total_seconds() / 3600

                # Calculate parking fee
                total_hours = int(hours)
                if hours > total_hours:
                    total_hours += 1

                fee = 20 + (total_hours * 10)

                # Apply 20% discount for stays longer than 8 hours
                if hours > 8:
                    fee = fee * 0.8

                print("\n===== PARKING BILL =====")
                print("Car plate:", plate)
                print("Entry time:", car["entry"].strftime("%Y-%m-%d %H:%M:%S"))
                print("Exit time:", exit_time.strftime("%Y-%m-%d %H:%M:%S"))
                print(f"Parking duration: {hours:.2f} hours")
                print(f"Total fee: {fee:.0f} Toman")

                parking.remove(car)
                found = True
                break

        if not found:
            print("Car not found in parking.")

    # Exit the program
    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid option. Please try again.")

def ohms_law():
    print("\n--- Ohm's Law ---")
    print("1. Find Voltage (V)")
    print("2. Find Current (I)")
    print("3. Find Resistance (R)")

    choice = input("Enter your choice: ")

    if choice == "1":
        current = float(input("Enter current (A): "))
        resistance = float(input("Enter resistance (Ohm): "))
        voltage = current * resistance
        print(f"Voltage = {voltage:.2f} V")

    elif choice == "2":
        voltage = float(input("Enter voltage (V): "))
        resistance = float(input("Enter resistance (Ohm): "))

        if resistance == 0:
            print("Resistance cannot be zero.")
        else:
            current = voltage / resistance
            print(f"Current = {current:.2f} A")

    elif choice == "3":
        voltage = float(input("Enter voltage (V): "))
        current = float(input("Enter current (A): "))

        if current == 0:
            print("Current cannot be zero.")
        else:
            resistance = voltage / current
            print(f"Resistance = {resistance:.2f} Ohm")

    else:
        print("Invalid choice.")


def power_calculator():
    print("\n--- Power Calculator ---")
    print("1. Find Power (P = VI)")
    print("2. Find Power (P = I²R)")
    print("3. Find Power (P = V²/R)")

    choice = input("Enter your choice: ")

    if choice == "1":
        voltage = float(input("Enter voltage (V): "))
        current = float(input("Enter current (A): "))
        power = voltage * current
        print(f"Power = {power:.2f} W")

    elif choice == "2":
        current = float(input("Enter current (A): "))
        resistance = float(input("Enter resistance (Ohm): "))
        power = current ** 2 * resistance
        print(f"Power = {power:.2f} W")

    elif choice == "3":
        voltage = float(input("Enter voltage (V): "))
        resistance = float(input("Enter resistance (Ohm): "))

        if resistance == 0:
            print("Resistance cannot be zero.")
        else:
            power = voltage ** 2 / resistance
            print(f"Power = {power:.2f} W")

    else:
        print("Invalid choice.")


def series_resistors():
    print("\n--- Series Resistors ---")

    n = int(input("How many resistors? "))

    total = 0

    for i in range(1, n + 1):
        resistance = float(input(f"Enter R{i} (Ohm): "))
        total += resistance

    print(f"Total Resistance = {total:.2f} Ohm")


def parallel_resistors():
    print("\n--- Parallel Resistors ---")

    n = int(input("How many resistors? "))

    reciprocal_sum = 0

    for i in range(1, n + 1):
        resistance = float(input(f"Enter R{i} (Ohm): "))

        if resistance <= 0:
            print("Resistance must be greater than zero.")
            return

        reciprocal_sum += 1 / resistance

    total = 1 / reciprocal_sum

    print(f"Equivalent Resistance = {total:.2f} Ohm")


def led_resistor():
    print("\n--- LED Resistor Calculator ---")

    supply_voltage = float(input("Enter supply voltage (V): "))
    led_voltage = float(input("Enter LED forward voltage (V): "))
    led_current_ma = float(input("Enter LED current (mA): "))

    led_current = led_current_ma / 1000

    if led_current <= 0:
        print("LED current must be greater than zero.")
        return

    if supply_voltage <= led_voltage:
        print("Supply voltage must be greater than LED voltage.")
        return

    resistor = (supply_voltage - led_voltage) / led_current

    print(f"Required Resistor = {resistor:.2f} Ohm")


def main():
    while True:

        print("\n========================================")
        print("   SMART ELECTRONIC COMPONENT CALCULATOR")
        print("========================================")

        print("1. Ohm's Law")
        print("2. Power Calculator")
        print("3. Series Resistors")
        print("4. Parallel Resistors")
        print("5. LED Resistor Calculator")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            ohms_law()

        elif choice == "2":
            power_calculator()

        elif choice == "3":
            series_resistors()

        elif choice == "4":
            parallel_resistors()

        elif choice == "5":
            led_resistor()

        elif choice == "6":
            print("\nThank you for using Smart Electronic Component Calculator!")
            break

        else:
            print("\nInvalid choice. Please try again.")


main()

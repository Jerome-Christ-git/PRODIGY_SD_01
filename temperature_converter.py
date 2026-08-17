"""
Temperature Conversion Program

Prodigy InfoTech - Software Development Internship
Task 01: Temperature Conversion Program

This program converts temperatures between Celsius,
Fahrenheit, and Kelvin.
"""


def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit."""
    return (celsius * 9 / 5) + 32


def celsius_to_kelvin(celsius):
    """Convert Celsius to Kelvin."""
    return celsius + 273.15


def fahrenheit_to_celsius(fahrenheit):
    """Convert Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5 / 9


def fahrenheit_to_kelvin(fahrenheit):
    """Convert Fahrenheit to Kelvin."""
    return (fahrenheit - 32) * 5 / 9 + 273.15


def kelvin_to_celsius(kelvin):
    """Convert Kelvin to Celsius."""
    return kelvin - 273.15


def kelvin_to_fahrenheit(kelvin):
    """Convert Kelvin to Fahrenheit."""
    return (kelvin - 273.15) * 9 / 5 + 32


def display_result(message):
    """Display conversion results in a formatted box."""
    print("\n" + "-" * 40)
    print(message)
    print("-" * 40)


def temperature_converter():
    """Run the temperature conversion program."""

    while True:
        print("\n" + "=" * 40)
        print("       TEMPERATURE CONVERTER")
        print("=" * 40)
        print("1. Celsius")
        print("2. Fahrenheit")
        print("3. Kelvin")
        print("4. Exit")

        choice = input("\nEnter your choice (1-4): ").strip()

        if choice == "4":
            print("\nThank you for using Temperature Converter!")
            break

        if choice not in ["1", "2", "3"]:
            print("\nInvalid choice. Please select 1, 2, 3, or 4.")
            continue

        try:
            temperature = float(input("Enter the temperature: "))

            if choice == "1":
                fahrenheit = celsius_to_fahrenheit(temperature)
                kelvin = celsius_to_kelvin(temperature)

                display_result(
                    f"{temperature:.2f} °C = {fahrenheit:.2f} °F\n"
                    f"{temperature:.2f} °C = {kelvin:.2f} K"
                )

            elif choice == "2":
                celsius = fahrenheit_to_celsius(temperature)
                kelvin = fahrenheit_to_kelvin(temperature)

                if kelvin < 0:
                    print(
                        "\nInvalid temperature. "
                        "Temperature cannot be below absolute zero."
                    )
                    continue

                display_result(
                    f"{temperature:.2f} °F = {celsius:.2f} °C\n"
                    f"{temperature:.2f} °F = {kelvin:.2f} K"
                )

            elif choice == "3":
                if temperature < 0:
                    print(
                        "\nInvalid temperature. "
                        "Kelvin cannot be negative."
                    )
                    continue

                celsius = kelvin_to_celsius(temperature)
                fahrenheit = kelvin_to_fahrenheit(temperature)

                display_result(
                    f"{temperature:.2f} K = {celsius:.2f} °C\n"
                    f"{temperature:.2f} K = {fahrenheit:.2f} °F"
                )

        except ValueError:
            print(
                "\nInvalid input. "
                "Please enter a numeric temperature."
            )


if __name__ == "__main__":
    temperature_converter()
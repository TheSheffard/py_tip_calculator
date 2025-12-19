def get_valid_input(prompt, input_type=float, allow_zero=True):
    """Get validated user input with error handling"""
    while True:
        try:
            value = input(prompt)

            # Check if input is empty
            if not value.strip():
                print("Error: Input cannot be empty. Please try again.")
                continue

            # Convert to appropriate type
            converted_value = input_type(value)

            # Additional validation for positive numbers
            if not allow_zero and converted_value <= 0:
                print(f"Error: Value must be greater than 0. Please try again.")
                continue
            elif allow_zero and converted_value < 0:
                print(f"Error: Value cannot be negative. Please try again.")
                continue

            return converted_value

        except ValueError:
            type_name = "number" if input_type in [
                float, int] else input_type.__name__
            print(f"Error: Please enter a valid {type_name}. Try again.")


def main():
    print("\n" + "="*40)
    print("Welcome to Dot Com Tip Calculator")
    print("="*40)

    # Get validated inputs
    total_bill = get_valid_input(
        "Please enter your total bill: $", float, allow_zero=False)
    tip_percentage = get_valid_input(
        "Please enter your tip percentage (e.g., 15 for 15%): ", float, allow_zero=True)
    num_people = get_valid_input(
        "How many people are splitting the bill? ", int, allow_zero=False)

    # Calculate results
    tip_amount = total_bill * (tip_percentage / 100)
    total_with_tip = total_bill + tip_amount
    amount_per_person = total_with_tip / num_people

    # Display results
    print("\n" + "-"*40)
    print("BILL SUMMARY")
    print("-"*40)
    print(f"Total Bill: ${total_bill:.2f}")
    print(f"Tip ({tip_percentage}%): ${tip_amount:.2f}")
    print(f"Total with Tip: ${total_with_tip:.2f}")
    print(f"Number of People: {num_people}")
    print("-"*40)
    print(f"EACH PERSON PAYS: ${amount_per_person:.2f}")
    print("="*40)

    # Ask if user wants to calculate another bill
    while True:
        another = input("\nCalculate another bill? (yes/no): ").lower().strip()
        if another in ['yes', 'y']:
            main()  # Restart the calculator
            return
        elif another in ['no', 'n']:
            print("\nThank you for using Dot Com Tip Calculator!")
            return
        else:
            print("Please enter 'yes' or 'no'.")


if __name__ == "__main__":
    main()

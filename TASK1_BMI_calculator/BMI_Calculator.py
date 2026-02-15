import datetime

# ---------- BMI CATEGORY FUNCTION ----------
def get_bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 25:
        return "Normal"
    elif 25 <= bmi < 30:
        return "Overweight"
    else:
        return "Obese"


# ---------- INPUT VALIDATION ----------
def get_valid_input(message):
    while True:
        try:
            value = float(input(message))
            if value <= 0:
                print("Value must be greater than zero.")
            else:
                return value
        except ValueError:
            print("Invalid input. Please enter a number.")


# ---------- SAVE DATA ----------
def save_data(weight, height, bmi, category):
    date = datetime.date.today()
    with open("bmi_data.txt", "a") as file:
        file.write(f"{date},{weight},{height},{bmi:.2f},{category}\n")


# ---------- VIEW HISTORY ----------
def view_history():
    try:
        with open("bmi_data.txt", "r") as file:
            records = file.readlines()

            if not records:
                print("No previous BMI records found.")
                return

            print("\n--- BMI HISTORY ---")
            for record in records:
                date, weight, height, bmi, category = record.strip().split(",")
                print(f"Date: {date} | BMI: {bmi} | Category: {category}")

    except FileNotFoundError:
        print("No data file found.")


# ---------- BMI ANALYSIS ----------
def bmi_analysis():
    try:
        with open("bmi_data.txt", "r") as file:
            records = file.readlines()

            bmi_values = [float(record.split(",")[3]) for record in records]

            if bmi_values:
                avg_bmi = sum(bmi_values) / len(bmi_values)
                print(f"\nAverage BMI: {avg_bmi:.2f}")
                print(f"Total Records: {len(bmi_values)}")
            else:
                print("No BMI data available.")

    except FileNotFoundError:
        print("No data available for analysis.")


# ---------- MAIN PROGRAM ----------
def main():
    while True:
        print("\n--- BMI CALCULATOR ---")
        print("1. Calculate BMI")
        print("2. View BMI History")
        print("3. BMI Analysis")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            weight = get_valid_input("Enter weight (kg): ")
            height = get_valid_input("Enter height (m): ")

            bmi = weight / (height ** 2)
            category = get_bmi_category(bmi)

            print(f"\nYour BMI: {bmi:.2f}")
            print(f"Category: {category}")

            save_data(weight, height, bmi, category)
            print("BMI data saved successfully.")

        elif choice == "2":
            view_history()

        elif choice == "3":
            bmi_analysis()

        elif choice == "4":
            print("Thank you for using BMI Calculator.")
            break

        else:
            print("Invalid choice. Try again.")


# ---------- PROGRAM START ----------
main()

import csv
from datetime import date

# The file where we'll store the food tracking data
CSV_FILE = 'vegan_food_tracker.csv'

def initialize_csv():
    """Creates the CSV file with headers if it doesn't exist."""
    try:
        with open(CSV_FILE, 'x', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['Date', 'Food', 'Calories', 'Protein (g)', 'Carbs (g)', 'Fat (g)'])
    except FileExistsError:
        pass  # File already exists

def add_food_item():
    """Prompts the user to add a new food item and saves it to the CSV."""
    food = input("Enter the food item: ")
    try:
        calories = float(input("Enter calories: "))
        protein = float(input("Enter protein (g): "))
        carbs = float(input("Enter carbs (g): "))
        fat = float(input("Enter fat (g): "))
    except ValueError:
        print("Invalid input. Please enter numbers for nutritional values.")
        return

    today = date.today().isoformat()
    with open(CSV_FILE, 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([today, food, calories, protein, carbs, fat])
    print(f"'{food}' has been added to your log for today.")

def view_todays_log():
    """Displays all food items logged for the current day."""
    today = date.today().isoformat()
    print("\n--- Today's Food Log ---")
    try:
        with open(CSV_FILE, 'r') as file:
            reader = csv.reader(file)
            header = next(reader)  # Skip header row
            found_items = False
            for row in reader:
                if row[0] == today:
                    print(f"- {row[1]}: {row[2]} kcal, {row[3]}g protein, {row[4]}g carbs, {row[5]}g fat")
                    found_items = True
            if not found_items:
                print("No food logged for today yet.")
    except FileNotFoundError:
        print("No food logged yet. Start by adding a food item.")
    print("------------------------\n")


def show_daily_summary():
    """Calculates and displays the total nutritional intake for the day."""
    today = date.today().isoformat()
    total_calories, total_protein, total_carbs, total_fat = 0, 0, 0, 0
    try:
        with open(CSV_FILE, 'r') as file:
            reader = csv.reader(file)
            next(reader)  # Skip header
            for row in reader:
                if row[0] == today:
                    total_calories += float(row[2])
                    total_protein += float(row[3])
                    total_carbs += float(row[4])
                    total_fat += float(row[5])

        print("\n--- Daily Nutritional Summary ---")
        print(f"Total Calories: {total_calories:.2f} kcal")
        print(f"Total Protein: {total_protein:.2f} g")
        print(f"Total Carbs: {total_carbs:.2f} g")
        print(f"Total Fat: {total_fat:.2f} g")
        print("---------------------------------\n")

    except (FileNotFoundError, StopIteration):
        print("No data available for today.")


def main():
    """Main function to run the food tracker application."""
    initialize_csv()
    while True:
        print("\nVegan Food Tracker Menu:")
        print("1. Add a food item")
        print("2. View today's food log")
        print("3. Show daily nutritional summary")
        print("4. Exit")
        choice = input("Choose an option (1-4): ")

        if choice == '1':
            add_food_item()
        elif choice == '2':
            view_todays_log()
        elif choice == '3':
            show_daily_summary()
        elif choice == '4':
            print("Happy eating!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 4.")

if __name__ == "__main__":
    main()

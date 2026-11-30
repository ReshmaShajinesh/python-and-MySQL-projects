import mysql.connector
from datetime import datetime

# ==========================================
# CURRENCY CONVERTER USING PYTHON AND MYSQL
# ==========================================

# DATABASE CONNECTION

def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="RESHMA2025",
        database="currency_converter"
    )


# CREATE DATABASE AND TABLES

def setup_database():

    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="RESHMA2025"
    )

    cursor = db.cursor()

    cursor.execute(
        "CREATE DATABASE IF NOT EXISTS currency_converter"
    )

    cursor.close()
    db.close()

    db = connect_db()
    cursor = db.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS currencies (
            currency_code VARCHAR(10) PRIMARY KEY,
            currency_name VARCHAR(50) NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS exchange_rates (
            id INT AUTO_INCREMENT PRIMARY KEY,
            from_currency VARCHAR(10),
            to_currency VARCHAR(10),
            rate DECIMAL(18,6) NOT NULL,
            UNIQUE KEY unique_pair
            (from_currency, to_currency)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS conversion_history (
            id INT AUTO_INCREMENT PRIMARY KEY,
            from_currency VARCHAR(10),
            to_currency VARCHAR(10),
            amount DECIMAL(18,2),
            converted_amount DECIMAL(18,2),
            conversion_date DATETIME
        )
    """)

    currencies = [
        ("USD", "US Dollar"),
        ("EUR", "Euro"),
        ("GBP", "British Pound"),
        ("INR", "Indian Rupee"),
        ("OMR", "Omani Rial"),
        ("AED", "UAE Dirham"),
        ("JPY", "Japanese Yen"),
        ("SAR", "Saudi Riyal")
    ]

    cursor.executemany("""
        INSERT IGNORE INTO currencies
        VALUES (%s, %s)
    """, currencies)

    db.commit()
    cursor.close()
    db.close()


# DISPLAY CURRENCIES

def display_currencies():

    db = connect_db()
    cursor = db.cursor()

    cursor.execute("SELECT * FROM currencies")

    records = cursor.fetchall()

    print("\n======= AVAILABLE CURRENCIES =======")

    for code, name in records:
        print(code, "-", name)

    cursor.close()
    db.close()


# ADD NEW CURRENCY

def add_currency():

    code = input("Enter currency code: ").upper().strip()
    name = input("Enter currency name: ").strip()

    if not code or not name:
        print("Currency code and name are required!")
        return

    db = connect_db()
    cursor = db.cursor()

    try:
        cursor.execute("""
            INSERT INTO currencies
            VALUES (%s, %s)
        """, (code, name))

        db.commit()

        print("Currency added successfully!")

    except mysql.connector.Error as e:
        print("Error:", e)

    finally:
        cursor.close()
        db.close()


# UPDATE EXCHANGE RATE

def update_rate():

    display_currencies()

    from_currency = input(
        "\nEnter source currency code: "
    ).upper().strip()

    to_currency = input(
        "Enter target currency code: "
    ).upper().strip()

    try:
        rate = float(input("Enter exchange rate: "))

        if rate <= 0:
            print("Rate must be greater than zero!")
            return

    except ValueError:
        print("Invalid exchange rate!")
        return

    db = connect_db()
    cursor = db.cursor()

    try:
        cursor.execute("""
            SELECT COUNT(*) FROM currencies
            WHERE currency_code IN (%s, %s)
        """, (from_currency, to_currency))

        if cursor.fetchone()[0] != 2:
            print("Invalid currency code!")

        elif from_currency == to_currency:
            print("Select two different currencies!")

        else:
            cursor.execute("""
                INSERT INTO exchange_rates
                (from_currency, to_currency, rate)
                VALUES (%s, %s, %s)
                ON DUPLICATE KEY UPDATE
                rate = VALUES(rate)
            """, (from_currency, to_currency, rate))

            db.commit()

            print("Exchange rate updated successfully!")

    finally:
        cursor.close()
        db.close()


# CONVERT CURRENCY

def convert_currency():

    display_currencies()

    from_currency = input(
        "\nEnter source currency: "
    ).upper().strip()

    to_currency = input(
        "Enter target currency: "
    ).upper().strip()

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

    except ValueError:
        print("Invalid amount!")
        return

    db = connect_db()
    cursor = db.cursor()

    try:
        cursor.execute("""
            SELECT COUNT(*) FROM currencies
            WHERE currency_code IN (%s, %s)
        """, (from_currency, to_currency))

        if cursor.fetchone()[0] != (
            1 if from_currency == to_currency else 2
        ):
            print("Invalid currency code!")
            return

        if from_currency == to_currency:
            rate = 1.0

        else:
            cursor.execute("""
                SELECT rate FROM exchange_rates
                WHERE from_currency = %s
                AND to_currency = %s
            """, (from_currency, to_currency))

            result = cursor.fetchone()

            if result is None:
                print("Exchange rate not found!")
                print("Please update the exchange rate first.")
                return

            rate = float(result[0])

        converted_amount = round(amount * rate, 2)

        print("\n========== CONVERSION RESULT ==========")
        print("Source Currency:", from_currency)
        print("Target Currency:", to_currency)
        print("Original Amount:", amount)
        print("Exchange Rate:", rate)
        print("Converted Amount:", converted_amount)
        print("=======================================")

        cursor.execute("""
            INSERT INTO conversion_history
            (from_currency, to_currency, amount,
             converted_amount, conversion_date)
            VALUES (%s, %s, %s, %s, %s)
        """, (
            from_currency,
            to_currency,
            amount,
            converted_amount,
            datetime.now()
        ))

        db.commit()

        print("Conversion saved successfully!")

    finally:
        cursor.close()
        db.close()


# VIEW CONVERSION HISTORY

def view_history():

    db = connect_db()
    cursor = db.cursor()

    cursor.execute("""
        SELECT * FROM conversion_history
        ORDER BY id DESC
    """)

    records = cursor.fetchall()

    print("\n========== CONVERSION HISTORY ==========")

    if not records:
        print("No conversion history found!")

    for record in records:

        print("\nTransaction ID:", record[0])
        print("From:", record[1])
        print("To:", record[2])
        print("Amount:", record[3])
        print("Converted Amount:", record[4])
        print("Date:", record[5])

    cursor.close()
    db.close()


# MAIN MENU

def main():

    try:
        setup_database()

        while True:

            print("\n")
            print("====================================")
            print("       CURRENCY CONVERTER")
            print("====================================")
            print("1. Convert Currency")
            print("2. Display Currencies")
            print("3. Add New Currency")
            print("4. Update Exchange Rate")
            print("5. View Conversion History")
            print("6. Exit")
            print("====================================")

            choice = input("Enter your choice: ").strip()

            if choice == "1":
                convert_currency()

            elif choice == "2":
                display_currencies()

            elif choice == "3":
                add_currency()

            elif choice == "4":
                update_rate()

            elif choice == "5":
                view_history()

            elif choice == "6":
                print("Thank you for using Currency Converter!")
                break

            else:
                print("Invalid choice! Try again.")

    except mysql.connector.Error as e:
        print("Database Error:", e)


# START PROGRAM

if __name__ == "__main__":
    main()
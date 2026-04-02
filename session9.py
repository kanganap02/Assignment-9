# Session 9 Assignment
# Read Northwind customer data from a file
# Store data in a list
# Sort and search customer records
# Use functions and a menu-driven loop

def load_customers(filename):
    customers = []

    try:
        with open(filename, "r", encoding="utf-8") as file:
            lines = file.readlines()

            # Skip header line
            for line in lines[1:]:
                parts = line.strip().split(",")

                # Make sure line has enough columns
                if len(parts) >= 11:
                    customer_id = parts[0]
                    company_name = parts[1]
                    contact_name = parts[2]
                    contact_title = parts[3]
                    address = parts[4]
                    city = parts[5]
                    region = parts[6]
                    postal_code = parts[7]
                    country = parts[8]
                    phone = parts[9]
                    fax = parts[10]

                    customer = (
                        customer_id,
                        company_name,
                        contact_name,
                        contact_title,
                        address,
                        city,
                        region,
                        postal_code,
                        country,
                        phone,
                        fax
                    )

                    customers.append(customer)

    except FileNotFoundError:
        print("Error: File not found.")
    except Exception as e:
        print("An error occurred:", e)

    return customers


def display_customers(customers):
    if not customers:
        print("No customer records to display.")
        return

    for customer in customers:
        print("-" * 60)
        print("Customer ID   :", customer[0])
        print("Company Name  :", customer[1])
        print("Contact Name  :", customer[2])
        print("Contact Title :", customer[3])
        print("Address       :", customer[4])
        print("City          :", customer[5])
        print("Region        :", customer[6])
        print("Postal Code   :", customer[7])
        print("Country       :", customer[8])
        print("Phone         :", customer[9])
        print("Fax           :", customer[10])
    print("-" * 60)


def sort_by_company_name(customers):
    sorted_customers = sorted(customers, key=lambda customer: customer[1].lower())
    print("\nCustomers sorted by company name:\n")
    display_customers(sorted_customers)


def sort_by_contact_name(customers):
    sorted_customers = sorted(customers, key=lambda customer: customer[2].lower())
    print("\nCustomers sorted by contact name:\n")
    display_customers(sorted_customers)


def search_by_company_name(customers):
    search_text = input("Enter company name to search: ").strip().lower()
    matches = []

    for customer in customers:
        if search_text in customer[1].lower():
            matches.append(customer)

    if matches:
        print("\nSearch results for company name:\n")
        display_customers(matches)
    else:
        print("No matching company names found.")


def search_by_contact_name(customers):
    search_text = input("Enter contact name to search: ").strip().lower()
    matches = []

    for customer in customers:
        if search_text in customer[2].lower():
            matches.append(customer)

    if matches:
        print("\nSearch results for contact name:\n")
        display_customers(matches)
    else:
        print("No matching contact names found.")


def display_menu():
    print("\n===== NORTHWIND CUSTOMER MENU =====")
    print("1. Display customers sorted by company name")
    print("2. Display customers sorted by contact name")
    print("3. Search customers by company name")
    print("4. Search customers by contact name")
    print("5. Exit")


def main():
    filename = "customers.csv"
    customers = load_customers(filename)

    if not customers:
        print("No customer data loaded. Program will end.")
        return

    while True:
        display_menu()
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            sort_by_company_name(customers)
        elif choice == "2":
            sort_by_contact_name(customers)
        elif choice == "3":
            search_by_company_name(customers)
        elif choice == "4":
            search_by_contact_name(customers)
        elif choice == "5":
            print("Exiting program. Goodbye.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()

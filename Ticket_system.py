import json
def load_ticket_data():
    try:
        with open("Ticket_Data.json", "r") as file:
            data = json.load(file)
            return data
    except:
        return "File not found or error in loading data"

def add_ticket(name, price, quantity):
    ticket_data = {
        "Ticket_Type": name,
        "Price": price,
        "Ticket_Sold": 0,
        "Quantity": quantity
    }
    tickets.append(ticket_data)

def update_ticket(ticket_name, new_price, new_quantity):
    tickets = load_ticket_data()

    for ticket in tickets:
        if ticket["Ticket_Type"] == ticket_name:
            ticket["Price"] = new_price
            ticket["Quantity"] = new_quantity
            break
    with open("Ticket_Data.json", "w") as file:
        json.dump(tickets, file, indent=4)

def delete_ticket(ticket_name):
    tickets = load_ticket_data()
    for ticket in tickets:
        if ticket["Ticket_Type"] == ticket_name:
            tickets.remove(ticket)
    with open("Ticket_Data.json", "w") as file:
        json.dump(tickets, file, indent=4)

        
def delete_ticket(tickets, name):
    for ticket in tickets:
        if ticket["Ticket_Type"] == name:
            tickets.remove(ticket)
            break


if __name__ == "__main__":
    print("1. Load Ticket Data")
    print("2. Add Ticket")
    print("3. Update Ticket")
    print("4. Delete Ticket")

    choice = input("Enter your choice: ")

    if choice == "1":
        data = load_ticket_data()
        print(data)

    elif choice == "2":
        tickets = load_ticket_data()
        name = input("Enter ticket name: ")
        price = float(input("Enter ticket price: "))
        quantity = int(input("Enter ticket quantity: "))
        add_ticket(tickets, name, price, quantity)

        with open("Ticket_Data.json", "w") as file:
            json.dump(tickets, file, indent=4)

        print("Ticket added successfully!")

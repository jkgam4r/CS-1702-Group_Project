import json
def load_ticket_data():
    try:
        with open("Ticket_Data.json", "r") as file:
            data = json.load(file)
            return data
    except:
        return "File not found or error in loading data"

def add_ticket(tickets, name, price, quantity):
    ticket_data = {
        "name": name,
        "price": price,
        "quantity": quantity
    }
    tickets.append(ticket_data)

def update_ticket(tickets, name, new_price, new_quantity):
    for ticket in tickets:
        if ticket["Ticket_Type"] == name:
            ticket["Price"] = new_price
            ticket["Quantity"] = new_quantity
            break
        
def delete_ticket(tickets, name):
    for ticket in tickets:
        if ticket["Ticket_Type"] == name:
            tickets.remove(ticket)
            break


if __name__ == "__main__":
    print("1. Load Ticket Data")
    print("2. Add Ticket")

    choice = input("Enter your choice: ")


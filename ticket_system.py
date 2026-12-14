import json
import re
def load_ticket_data():
    
    try:
        with open("Ticket_Data.json", "r") as file:
            data = json.load(file)
        
            check_data = load_ticket_data()
            if type(check_data) != list:
                return("Ticket data is not a list.")
            else:
                return data
            
    except Exception as e:
        print(e)
        return []

def add_ticket(name, price, quantity):
    tickets = load_ticket_data()
    
    for ticket in tickets:
        if ticket["Ticket_Type"].lower() == name.lower():
            return "Error: Ticket name already exists."
        elif type(price) != float:
            return 'Error: Invalid price'
        elif type(quantity) != int:
            return 'Error: Invalid quantity'

    ticket_data = {
        "Ticket_Type": name.lower(),
        "Price": price,
        "Ticket_Sold": 0,
        "Quantity": quantity
    }
    tickets.append(ticket_data)
    
    try:
        with open("Ticket_Data.json", "w") as file:
            json.dump(tickets, file, indent=4)
            return "Ticket added succesfully"
    except Exception as e:
        print(e)
        return "Error adding ticket."

def update_ticket(ticket_name, new_price, new_quantity):
    tickets = load_ticket_data()

    for ticket in tickets:
        if ticket["Ticket_Type"].lower() == ticket_name.lower():
            ticket["Price"] = new_price
            ticket["Quantity"] = new_quantity
            
            try:
                with open("Ticket_Data.json", "w") as file:
                    json.dump(tickets, file, indent=4)
                return f"Ticket '{ticket_name}' updated successfully."
            except Exception as e:
                print(e)
                return "Error updating ticket."
        else:
            return f"Ticket '{ticket_name}' not found."

    

def delete_ticket(ticket_name):
    tickets = load_ticket_data()

    for ticket in tickets:
        if ticket["Ticket_Type"].lower() == ticket_name.lower():
            tickets.remove(ticket)
            try:
                with open("Ticket_Data.json", "w") as file:
                    json.dump(tickets, file, indent=4)
                return f"Ticket '{ticket_name}' deleted successfully."
            except Exception as e:
                print(e)
                return "Error deleting ticket."
        else:
            return f"Ticket '{ticket_name}' not found"
            


if __name__ == "__main__":

    while True:
        print("1. Load Ticket Data")
        print("2. Add Ticket")
        print("3. Update Ticket")
        print("4. Delete Ticket")
        print("5. Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == "1":
            data = load_ticket_data()

            print("\nTicket Data:")
            print("------------")

            for ticket in data:
                print(f"Ticket Type: {ticket['Ticket_Type']}")
                print(f"Price: £{ticket['Price']}") 
                print(f"Quantity: {ticket['Quantity']}")
                print(f"Tickets Sold: {ticket['Ticket_Sold']}")
                print("------------")
            
            
        elif choice == "2":
            name = input("Enter ticket name: ")
            price = input("Enter ticket price: ")
            quantity = input("Enter ticket quantity: ")
            error_message = add_ticket(name, price, quantity)
            if error_message:
                print(error_message)
            else:
                print("Ticket added successfully!")
        
        elif choice == "3":
            tickets = load_ticket_data()
            ticket_name = input("Enter the ticket name to update: ")
            new_price = float(input("Enter the new price: "))
            new_quantity = int(input("Enter the new quantity: "))

            update_ticket(ticket_name, new_price, new_quantity)
            
            print("Ticket updated successfully!")
            
        elif choice == "4":
            tickets = load_ticket_data()
            ticket_name = input("Enter the ticket name to delete: ")
            
            delete_ticket(ticket_name)
            print("Ticket deleted successfully!")
        
        elif choice == "5":
            print("Exiting the program.")
            break

     
from Ticket_system import add_ticket, load_ticket_data, update_ticket, delete_ticket

def test_add_ticket():
    tickets = []

    add_ticket(tickets, "VIP", 100, 50)

    assert len(tickets) == 1
    assert tickets[0]["name"] == "VIP"
    assert tickets[0]["price"] == 100
    assert tickets[0]["quantity"] == 50

def test_load_ticket_data():
    data = load_ticket_data()
    print(data)

    assert data != "File not found or error in loading data"

def test_update_ticket():

    tickets = [
        {
            "Ticket_Type": "Vip",
            "Price": 100,
            "Quantity": 50
        }
    ]

    update_ticket(tickets, "Vip", 120, 40)

    assert tickets[0]["Price"] == 120
    assert tickets[0]["Quantity"] == 40

def test_delete_ticket():
    tickets = [
        {
            "Ticket_Type": "Vip",
            "Price": 100,
            "Quantity": 50
        }
    ]

    delete_ticket(tickets, "Vip")
    assert len(tickets) == 0

from Ticket_system import add_ticket, load_ticket_data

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


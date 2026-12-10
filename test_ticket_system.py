from Ticket_system import add_ticket, load_ticket_data

from Ticket_system import add_ticket

def test_add_ticket():
    tickets = []

    add_ticket(tickets, "VIP", 100, 50)

    assert len(tickets) == 1
    assert tickets[0]["name"] == "VIP"
    assert tickets[0]["price"] == 100
    assert tickets[0]["quantity"] == 50

def test_view_ticket_data():
     data = load_ticket_data()
     assert data[0]["name"] == "VIP"

    


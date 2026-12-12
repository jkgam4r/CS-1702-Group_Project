from Ticket_system import add_ticket, load_ticket_data, update_ticket, delete_ticket

def test_add_ticket():
    add_ticket("VIP", 100, 50)

    data = load_ticket_data()
    assert len(data) == 1
    assert data[-1]["Ticket_Type"] == "VIP"
    assert data[-1]["Price"] == 100
    assert data[-1]["Quantity"] == 50

def test_load_ticket_data():
    data = load_ticket_data()
    print(data)

    assert data != "File not found or error in loading data"

def test_update_ticket():
    update_ticket("Vip", 120, 40)
    data = load_ticket_data()
    for ticket in data:
        if ticket["Ticket_Type"] == "Vip":
            assert ticket["Price"] == 120
            assert ticket["Quantity"] == 40

def test_delete_ticket():
    add_ticket("Test", 10, 5)
    delete_ticket("Test")
    data = load_ticket_data()
    found = False
    for ticket in data:
        if ticket["Ticket_Type"] == "Test":
            found = True
    assert found == False

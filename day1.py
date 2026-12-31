inventory = [
{"name": "Multimeter", "quantity": 5, "id": "E0001"},
{"name": "Tool Kit", "quantity": 3, "id": "E0002"},
{"name": "Safety Goggle", "quantity": 10, "id": "E0003"},
{"name": "Laptop","quantity":4,"id":"E0004"}
]
def show_inventory():
     for item in inventory:
        print("Equipment:",item["name"])
        print("Quantity:",item["quantity"])
        print("ID:",item["id"])
        print("--------------")
def search_inventory():
    answer=input("What is the item that you need: ")
    found= False
    for item in inventory:
            if item["name"].lower()==answer.lower():
                print("Equipment found!")
                print("Name:",item["quantity"])
                print("Quantity:",item["quantity"])
                print("ID:",item["id"])
    if not found:
                print("Equipment not found")
search_inventory()

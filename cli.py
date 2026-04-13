import requests

BASE_URL = "http://127.0.0.1:5000"

while True:
    print("\n1. View items")
    print("2. Add item")
    print("3. Exit")

    choice = input("Choose: ")

    if choice == "1":
        res = requests.get(f"{BASE_URL}/items")
        print(res.json())

    elif choice == "2":
        name = input("Name: ")
        price = int(input("Price: "))

        res = requests.post(f"{BASE_URL}/items", json={
            "name": name,
            "price": price
        })

        print(res.json())

    elif choice == "3":
        break
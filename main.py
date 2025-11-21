#MOHAMMAD.NEDAEIZADEH
#MINI STORE MAIN PROGRAM

from store import Store
from cart import Cart
from user import Customer
#admin
ADMIN_USER = "admin"
ADMIN_PASS = "1234"

#SPECIAL SECTION FOR STORE MANAGERS
def manager_portal(store: Store):
    print("\n welcome to store Manager Login")
    username = input("USERNAME: ")
    password = input("PASSWORD: ")
    if username != ADMIN_USER or password != ADMIN_PASS:
        print("login failed!!!!please try again bro")
        return
    print("login successful! Welcome, Manager.")

    while True:
        print("\n=====MANAGER MENU=====")
        print("1. ADD PRODUCT")
        print("2. VIEW PRODUCT LIST")
        print("3. RETURN TO MAIN MENU")
        choice = input("ENTER CHOICE: ")

        if choice == "1":
            while True:
                name = input("enter product name (or 'done' to finish): ")
                if name.lower() == "done":
                    break
                category = input("enter product category: ")
                try:
                    price = float(input("ENTER PRICE: "))
                    stock = int(input("ENTER STOCK: "))
                    store.add_product(name, category, price, stock)
                    print(f"added {name} ({category}) - ${price:.2f} (stock: {stock})")
                except ValueError:
                    print("invalid input.")
        elif choice == "2":
            store.list_products()
        elif choice == "3":
            break
        else:
            print("invalid choice!")

#CUSTOMER SPECIFIC SECTION

def customer_portal(store: Store):
    username = input("enter your name: ")
    customer = Customer(username)
    cart = Cart()

    while True:
        print(f"\nhello {username}!!! choose an option:")
        store.list_products()
        print("\n1. ADD ITEM TO CART")
        print("2. REMOVE ITEM FROM CART")
        print("3. VIEW CART")
        print("4. CHECKOUT")
        print("5. RETURN TO MAIN MENU")
        choice = input("ENTER CHOICE: ")

        if choice == "1":
            name = input("ENTER PRODUCT NAME: ")
            product = store.find_product(name)
            if not product:
                print("PRODUCT NOT FOUND!!!!")
                continue
            try:
                qty = int(input("ENTER QUANTITY: "))
                cart.add_to_cart(product, qty)
            except ValueError:
                print("INVALID NUMBER!!!!!!!")
        elif choice == "2":
            name = input("ENTER PRODUCT NAME TO REMOVE: ")
            cart.remove_from_cart(name)
        elif choice == "3":
            cart.view_cart()
        elif choice == "4":
            customer.checkout(cart)
            break
        elif choice == "5":
            break
        else:
            print("INVALID CHOICE!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
#run main

def main():
    store = Store()
    while True:
        print("\n============================")
        print("MINI STORE MANAGEMENT SYSTEM")
        print("============================")
        print("1. STORE MANAGER")
        print("2. CUSTOMER")
        print("3. EXIT PROGRAM")
        choice = input("ENTER CHOICE: ")

        if choice == "1":
            manager_portal(store)
        elif choice == "2":
            customer_portal(store)
        elif choice == "3":
            print("GOODBYEEE MY FRIEND SEE YOU LATER AGAIN ;D")
            break
        else:
            print("invalid choice!")

if __name__ == "__main__":
    main()
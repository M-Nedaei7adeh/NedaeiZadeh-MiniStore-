#MOHAMMAD.NEDAEIZADEH
#CARTITEM AND CART CLASSES FOR MANAGING CUSTOMER SHOPPING CARTS

from product import Product

class CartItem:
    def __init__(self, product: Product, quantity: int):
#PRODUCT OBJECT
        self.product = product
#QUANTITY PURCHASED OF THE PRODUCT
        self.quantity = quantity

class Cart:
    def __init__(self):
#SHOPPING CART PRODUCT LIST
        self.items: list[CartItem] = []
    
#ADD PRODUCT TO CART
    def add_to_cart(self, product: Product, quantity: int) -> None:
        if quantity > product.stock:
            print(f"there is not enough stock of {product.name}!!!!good bye my friend")
            return
        for item in self.items:
            if item.product.name.lower() == product.name.lower():
                item.quantity += quantity
                product.stock -= quantity
                print(f"added {quantity} * {product.name} to cart.")
                return
        self.items.append(CartItem(product, quantity))
        product.stock -= quantity
        print(f"added {quantity} * {product.name} to cart.")

#REMOVE PRODUCT FROM SHOPPING CART
    def remove_from_cart(self, product_name: str) -> None:
        for item in self.items:
            if item.product.name.lower() == product_name.lower():
                item.product.stock += item.quantity
                self.items.remove(item)
                print(f"removed {product_name} from cart.")
                return
            print("product not found in shopping cart.")

#SHOW SHOPPING CART ITEMS
    def view_cart(self) -> None:
        if not self.items:
            print("THE SHOPPING CART IS EMPTY!!!!")
            return
        print("\n your Cart:")
        total = 0
        for i in self.items:
            subtotal = i.product.price * i.quantity
            print(f"- {i.product.name} * {i.quantity} = ${subtotal:.2f}")
            total += subtotal
        print(f"total: ${total:.2f}")

    def total_price(self) -> float:
#CALCULATE THE TOTAL AMOUNT OF THE SHOPPING CART
        return sum(i.product.price * i.quantity for i in self.items)

       

# E-COMMERCE CART SYSTEM
# Base Class
class User:
    def __init__(self):
        self.name = ""

    def setName(self, n):
        self.name = n

    def showRole(self):
        print("User:", self.name)


# Admin Class - Inheritance
class Admin(User):

    def showRole(self):
        print("Admin:", self.name)


# Customer Class - Inheritance
class Customer(User):

    def showRole(self):
        print("Customer:", self.name)


# Shop Class
class Shop:

    def __init__(self):
        self.products = ["Laptop", "Mobile", "Headphone"]
        self.prices = [50000, 20000, 1500]
        self.count = 3

    # Display Products
    def showProducts(self):
        print("\n----- AVAILABLE PRODUCTS -----")

        for i in range(self.count):
            print(i + 1, ".", self.products[i],
                  "- Rs.", self.prices[i])

    # Add New Product
    def addNewProduct(self, name, price):

        if self.count >= 10:
            print("Product list is full!")
            return

        self.products.append(name)
        self.prices.append(price)
        self.count += 1

        print("Product added successfully!")

    # Add Product to Cart
    def addToCart(self, cart, productNo):

        if productNo < 1 or productNo > self.count:
            print("Invalid product number!")
            return

        cart[productNo - 1] += 1
        print("Product added to cart!")

    # View Cart
    def viewCart(self, cart):

        total = 0
        empty = True

        print("\n----- YOUR CART -----")

        for i in range(self.count):

            if cart[i] > 0:
                empty = False

                amount = self.prices[i] * cart[i]

                print(self.products[i],
                      "x", cart[i],
                      "= Rs.", amount)

                total += amount

        if empty:
            print("Your cart is empty!")
        else:
            print("Total Amount: Rs.", total)

    # Checkout
    def checkout(self, cart):

        empty = True

        for i in range(self.count):
            if cart[i] > 0:
                empty = False

        if empty:
            print("Your cart is empty!")
            return

        print("\n----- BILL -----")

        self.viewCart(cart)

        print("Order placed successfully!")
        print("Thank you for shopping!")

        for i in range(10):
            cart[i] = 0


# Main Function
def main():

    shop = Shop()
    admin = Admin()
    customer = Customer()

    cart = [0] * 10

    print("===== E-COMMERCE CART SYSTEM =====")
    print("1. Admin Login")
    print("2. Customer Login")

    role = int(input("Enter choice: "))

    name = input("Enter your name: ")

    # Admin Login
    if role == 1:

        admin.setName(name)
        admin.showRole()

        while True:

            print("\n1. View Products")
            print("2. Add Product")
            print("3. Exit")

            choice = int(input("Enter choice: "))

            if choice == 1:
                shop.showProducts()

            elif choice == 2:

                productName = input("Enter product name: ")
                price = int(input("Enter price: "))

                shop.addNewProduct(productName, price)

            elif choice == 3:
                break

            else:
                print("Invalid choice!")

    # Customer Login
    elif role == 2:

        customer.setName(name)
        customer.showRole()

        while True:

            print("\n1. View Products")
            print("2. Add to Cart")
            print("3. View Cart")
            print("4. Checkout")
            print("5. Exit")

            choice = int(input("Enter choice: "))

            if choice == 1:

                shop.showProducts()

            elif choice == 2:

                shop.showProducts()

                productNo = int(input("Enter product number: "))

                shop.addToCart(cart, productNo)

            elif choice == 3:

                shop.viewCart(cart)

            elif choice == 4:

                shop.checkout(cart)

            elif choice == 5:
                break

            else:
                print("Invalid choice!")

    else:
        print("Invalid login choice!")


# Program Execution
main()

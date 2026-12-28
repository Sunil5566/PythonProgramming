class Mobile:
    

    def __init__(self, brand, price):
        self.brand = brand
        self.price = price

    def show_details(self):
        print(f"Mobile phone brand is: {self.brand}.")
        print(f"Mobile phone price is: {self.price}.")

Mbl1 = Mobile("Iphone", 120000)        
Mbl2 = Mobile("Samsung", 27000)

Mbl1.show_details()
Mbl2.show_details()

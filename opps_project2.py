class Amazonmart:
    def __init__(self):
        self.username=''
        self.password=''
        self.loggedin=False
        self.cart=[]
        self.rewards=0
        self.products = {
            
                    "1": {
                "name": "Electronics",
                "items": {
                    "1": {
                        "name": "TV",
                        "specs": {
                            "Model": "33289jdk1",
                            "Color": "Black",
                            "Price": "₹200000",
                            "Size": "78 inch"
                        }
                    },
                    "2": {
                        "name": "Mobile",
                        "specs": {
                            "Name": "Samsung",
                            "Color": "Blue",
                            "Price": "₹75000",
                            "RAM": "12GB",
                            "Storage": "1TB",
                            "Camera": "120MP + 120MP + 50MP",
                            "Battery": "5000mAh"
                        }
                    }
                }
            },
            "2": {
                "name": "Vegetables",
                "items": {
                    "1": {
                        "name": "Cabbage",
                        "specs": {
                            "Type": "City",
                            "Decomposition Date": "22-08-2022",
                            "Price": "₹500/kg",
                            "Weight": "1kg"
                        }
                    },
                    "2": {
                        "name": "Tomato",
                        "specs": {
                            "Type": "City",
                            "Decomposition Date": "22-08-2022",
                            "Price": "₹500/kg",
                            "Weight": "1kg"
                        }
                    }
                }
            },
            "3": {
                "name": "Men's Wear",
                "items": {
                    "1": {
                        "name": "AMX Shirt",
                        "specs": {
                            "Name": "AMX-Shirt",
                            "Price": "₹8000",
                            "Color": "Black-Red",
                            "Discount": "20%"
                        }
                    },
                    "2": {
                        "name": "ZARA Shirt",
                        "specs": {
                            "Name": "ZARA-Shirt",
                            "Price": "₹7000",
                            "Color": "Black-Blue",
                            "Discount": "20%"
                        }
                    }
                }
            },
            "4": {
                "name": "Women's Wear",
                "items": {
                    "1": {
                        "name": "Leggings",
                        "specs": {
                            "Name": "LEG-Shirt",
                            "Price": "₹8000",
                            "Color": "Black-Red",
                            "Discount": "20%"
                        }
                    },
                    "2": {
                        "name": "Pant",
                        "specs": {
                            "Name": "Pant-Shirt",
                            "Price": "₹7000",
                            "Color": "Black-Blue",
                            "Discount": "20%"
                        }
                    }
                }
            },
            "5": {
                "name": "Home & Kitchen Appliances",
                "items": {
                    "1": {
                        "name": "Refrigerator",
                        "specs": {
                            "Brand": "LG",
                            "Capacity": "350L",
                            "Price": "₹65000",
                            "Energy Rating": "4 Star"
                        }
                    },
                    "2": {
                        "name": "Microwave Oven",
                        "specs": {
                            "Brand": "Samsung",
                            "Capacity": "28L",
                            "Price": "₹15000",
                            "Type": "Convection"
                        }
                    }
                }
            },
            "6": {
                "name": "Kids Clothes, Toys, and Kids Wear",
                "items": {
                    "1": {
                        "name": "Toy Car",
                        "specs": {
                            "Brand": "Hot Wheels",
                            "Color": "Red",
                            "Price": "₹500"
                        }
                    },
                    "2": {
                        "name": "Kids T-Shirt",
                        "specs": {
                            "Brand": "Puma Kids",
                            "Color": "Blue",
                            "Price": "₹900",
                            "Size": "Small"
                        }
                    }
                }
            },
            "7": {
                "name": "Sports & Outdoor Stuff",
                "items": {
                    "1": {
                        "name": "Cricket Bat",
                        "specs": {
                            "Brand": "SS Ton",
                            "Material": "English Willow",
                            "Price": "₹7000"
                        }
                    },
                    "2": {
                        "name": "Football",
                        "specs": {
                            "Brand": "Nivia",
                            "Material": "Synthetic Leather",
                            "Price": "₹1200"
                        }
                    }
                }
            },
            "8": {
                "name": "Beauty & Personal Care",
                "items": {
                    "1": {
                        "name": "Face Cream",
                        "specs": {
                            "Brand": "Nivea",
                            "Type": "Moisturizer",
                            "Price": "₹250"
                        }
                    },
                    "2": {
                        "name": "Shampoo",
                        "specs": {
                            "Brand": "Dove",
                            "Volume": "650ml",
                            "Price": "₹499"
                        }
                    }
                }
            },
            "9": {
                "name": "Books & Novels",
                "items": {
                    "1": {
                        "name": "Atomic Habits",
                        "specs": {
                            "Author": "James Clear",
                            "Genre": "Self-Help",
                            "Price": "₹499"
                        }
                    },
                    "2": {
                        "name": "The Alchemist",
                        "specs": {
                            "Author": "Paulo Coelho",
                            "Genre": "Fiction",
                            "Price": "₹399"
                        }
                    }
                }
            }
        }
        self.menu()
        
    
    def menu(self):
        user_input=input("""
                         Welcome to AmazonMart 
                         1.Click 1 to singup
                         2.Click 2 to login
                         3.Click 3 to see the Product Categoryies
                         4.Click 4 to select a product
                         5.Click 5 to see the specification
                         6.Click 6 to  add to cart
                         7.Click 7 to Place the Order
                         8.Click 8 to choose the Payment mode
                         9.Click 9 to see order rewards
                         10.Click any other key to exit
                         """)
        if user_input == '1':
            self.singup()
        elif user_input == '2':
            self.login()
        elif user_input == '3':
            self.Product()
        elif user_input == '4':
            self.Product()
        elif user_input == '5':
            self.Product()
        elif user_input == '6':
            self.add_to_cart()
        elif user_input == '7':
            self.place_order()
        elif user_input == '8':
            self.payment_mode()
        elif user_input == '9':
            self.view_rewards()
        else:
            print("Thank you for visiting AmazonMart")
            exit()
        
        
    def singup(self):
        email=input("Enter your email here -->")
        pwd=input("Enter your password here -->")
        self.username=email
        self.password=pwd
        print("You have Successfully singed up to AmazonMart")
        print("\n")
        self.menu()
        
    def login(self):
        if self.username== '' and self.password== '':
            print("Please signup first to login by Pressing 1")
        else:
            uname=input("Enter your username here -->")
            pwd=input("Enter your Password here -->")
            if self.username== uname and self.password== pwd:
                print("You have successfully Logged into AmazonMart")
                self.loggedin=True
            else:
                print("Invalid Username or Password")
        print("\n")
        self.menu()

    def Product(self):
        if self.loggedin == True:
            print(f"\nSelect a Product Category:\n")
        else:
            print("Please login first to see the products by pressing 2")
            print("\n")
            self.menu()
            for key, value in self.products.items():
                print(f"{key}. {value['name']}")
            print("0. Back")

            pro_input = input("\nEnter your choice: ")

            if pro_input in self.products:
                self.specification(pro_input)
            elif pro_input == "0":
                self.menu()
            else:
                print("Invalid input. Try again.")
                self.Product()

    def specification(self, category_key):
        category = self.products[category_key]
        print(f"\nYou selected: {category['name']}\n")

        for key, item in category["items"].items():
            print(f"{key}. {item['name']}")
        print("0. Back")

        item_choice = input("\nEnter your choice: ")

        if item_choice in category["items"]:
            specs = category["items"][item_choice]["specs"]
            print(f"\n{category['items'][item_choice]['name']} Specifications:")
            print("-" * 40)
            for spec_name, spec_value in specs.items():
                print(f"{spec_name}: {spec_value}")
            print("-" * 40)

            # ✅ Option to add item to cart
            add_choice = input("\nDo you want to add this item to your cart? (y/n): ").lower()
            if add_choice == "y":
                self.cart.append(category["items"][item_choice])
                print("🛒 Item added to cart!")

        elif item_choice == "0":
            self.Product()
        else:
            print("Invalid choice.")
        self.menu()
        
    def add_to_cart(self):
        if not self.cart:
            print("Your Cart is empty.Please add items first")
        else:
            print("\n Items in your cart:")
            for i , item in enumerate(self.cart,start=1):
                print(f'{i}.{item['name']}-{item['specs']['Price']}')
        self.menu()
        
    def place_order(self):
        if not self.cart:
            print("Your Cart is empty.Please add items first before placeing an order")
        else:
            print("Your order has been placed successfully")
            self.rewards +=10
            self.cart.clear()
        self.menu()
    
    def payment_mode(self):
        print("\nSelect a payment mode: Credit Card\n2. Debit Card\n3. Net Banking\n4. Cash on Delivery")
        pay_choice=input("Enter your choice:")
        print("Payment is successful.Thank you for the Shopping")
        self.menu()
    
    def view_rewards(self):
        print(f"You have {self.rewards} rewards points")
        self.menu()




# Run the program
if __name__ == "__main__":
    app = Amazonmart()
    app.Product()

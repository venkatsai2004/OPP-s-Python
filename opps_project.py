class Facebook:
    def __init__(self):
        self.username = ''
        self.password = ''
        self.loggedin = False
        self.menu()
    
    
    
    def menu(self):
        user_input=input("""Welcome to Facebook how do you like to proceed?
                         1.Press 1 to signup 
                         2.Press 2 to login 
                         3.Press 3 to write a post
                         4.Press 4 to message a friend 
                         5. Press any other key to exit
                          ->
                         """)
        if user_input == '1':
            self.signup()
        elif user_input == '2':
            self.login()
        elif user_input == '3':
            self.my_post()
        elif user_input == '4':
            self.send_mess()
        else:
            exit()
            
    def signup(self):
        email=input("Enter your email here :")
        pwd=input("setup your password :")
        self.username=email
        self.password=pwd
        print("You have sussessfully signed up")
        print('\n')
        self.menu()
        
    def login(self):
        if self.username== '' and self.password == '':
            print("Please signup first to login by pressing 1")
        else:
            uname= input("enter your email/username:")
            pwd=input("Enter ypur password :")
            if self.username == uname and self.password == pwd:
                print("You have sussessfully logged in")
                self.loggedin=True
                # print('\n')
                # self.menu()
            else:
                print("Invalid username or password")
        print('\n')
        self.menu()
    
    def my_post(self):
        if self.loggedin == True:
            txt= input("Enter your mesasge here:")
            print(f'Following content ga been posted: {txt}')
        else:
            print("Please login to write a post something......")
        #     print("You can write a post by pressing 3")
        # else:
        #     print("Please login to write a post by pressing 2")
        print("\n")
        self.menu()
    
    def send_mess(self):
        if self.loggedin == True:
            txt=input("enter your message ")
            frnd=input("whom to send the mgs?")
            print(f'your message has been sent to {frnd}')
            
        else:
            print("Please login to send a message by pressing 2 to send the message")
        print("\n")
        self.menu()
        
        
    
            
user1=Facebook()
 
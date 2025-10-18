import re


class JEEMains:
    def __init__(self):
        self.users={}
        self.current_user = None
        self.logined = False
        self.menu()

        # self.register = {
        #     '1': {
        #         'name': '',
        #         'email': '',
        #         'Candiate Name':'',
        #         'Mobile Number': '',
        #         'Password': '',
        #         'Confirm Password': ''
        #     }
        # }
        # self.menu()
        
        # self.Personal={
        #     '3':{
        #         'Father name':'',
        #         'Mother name':'',
        #         'Gender':'',
        #         'Address':{
        #             'House no':'',
        #             'Street name ':'',
        #             'City':'',
        #             'State':'',
        #             'Pincode':'',
        #             'Country':''
        #         },
        #         'Alternative Mobile Number': '',
        #         'Alternative Email': '',
        #         'Date-of-Birth': '', 
        #     }
        # }

    def menu(self):
        user_input = input("""
        Welcome to JEEMains Application 
        1. To Register please click 1
        2. Please login to fill personal details click 2
        3. To Fill Your Personal Details click 3
        4. To Fill Your Education Details click 4 
        5. To Choose Which Paper You Want to write click 5
        6. To Choose the Exam Center click 6
        7. To Make Payment click 7
        8. To See The Application form click 8
        9. To Exit click 9
        Enter your choice:
        """)

        if user_input == '1':
            self.register_user()
        elif user_input == '2':
            self.login()
        elif user_input == '3':
            self.Personal_Details()
        elif user_input == '4':
            self.Education()
        elif user_input == '5':
            self.Paper()
        elif user_input == '6':
            self.Exam_Center()
        elif user_input == '7':
            self.payment()
        elif user_input == '8':
            self.Application_form()
        elif user_input == '9':
            print("Best of Luck for Your JEE 2026 Exam")
            exit()
        else:
            print("Invalid choice. Try again.")
            self.menu()

    def register_user(self):
        print("\nEnter your details Below:")
        fields=['name','email','Mobile Number','Password',"Confrim Password"]
        user_data={}
        
        for field in fields:
            value=input(f"Enter your {field}:")
            user_data[field]=value
            
            
        if user_data['Password'] != user_data['Confrim Password']:
            print("Password and confrim Password dont not match please check it")
            self.register_user()
            return
        
        user_id=len(self.users)+1
        self.users[str(user_id)]=user_data
        print('\nRegistration Successful!')
        print("Your Data:",user_data)
        self.menu()
                
        # for field in fields:
        #     value=input(f"Enter your {field}:")
        #     setattr(self,field.replace('','_'),value)
        #     self.register['1'][field]=value
        
    def login(self):
        username=input("Enter your username here -->")
        password=input("Enter your Password here -->")
        
        for user_id,user_data in self.users.items():
            if (user_data['email']== username or  user_data ['name']== username) and user_data['Password'] == password:
                self.current_user=user_id
                self.logined=True
                print("You have successfully Logged into JEEMains application Portal")
                print("Please fill Personal Details by pressing 3")
                print('\n')
                self.menu()
                return
        
        print("Invalid username ot password")
        print('\n')
        self.menu()

    # Dummy placeholders for now:
    def Personal_Details(self):
        if not self.logined or self.current_user is None:
            print("Please login first to fill personal details.")
            self.menu()
            return
        
        print("\n Please fill your personal details below:")
        user_data=self.users[self.current_user]
        user_data['Personal']={}
        Personal_fields=['Father name','Mother name','Gender','Alternative Mobile Number',
                         'Alternative Email','Date-of-Birth']
        for field in Personal_fields:
            value=input(f"Enter your {field}:")
            # setattr(self,field.replace('','_'),value)
            user_data['Personal'][field]=value
            
        print("\n enter yourAddress:")
        Address_fields=['House no','Street name ','City','State','Pincode','Country']
        user_data['Personal']['Address']={}
        
        for field in Address_fields:
            value=input(f"Enter your {field}:")
            # setattr(self,field.replace('','_'),value)
            user_data['Personal']['Address'][field]=value
            
        print("Personal Details saved successfully!")
        print("Your Data:",user_data['Personal'])
        print("Fill your Education Details by pressing 4")
        print('\n')
        self.menu()

    def Education(self):
        print("Fill Education Details Below --> ")
        user_data=self.users[self.current_user]
        user_data['Education']={}
        #10th
        user_data['Education']['10th']={}
        Education_10th_fields=['SSC borad name','School name','Percentage','Year of Passing','State','Country']
        for field in Education_10th_fields:
            value=input(f'Enter your {field}:')
            user_data['Education']['10th'][field]=value
        #12th
        user_data['Education']['12th']={}
        Education_12th_fields=['12th borad name','Collge or School name ','Percentage','Year of Passing','State','Country']
        for field in Education_12th_fields:
            value=input(f"Enter your {field}:")
            user_data['Education']['12th'][field]=value
        #Graduation
        user_data['Education']['Graduation']={}    
        Education_Graduation_fields=['Collge name ','Percentage','Year of Passing','State','Country']
        for field in Education_Graduation_fields:
            value=input(f"Enter your {field}:")
            user_data['Education']['Graduation'][field]=value
            
        print('Education Details saved successfully!')
        print("Your Data:",user_data['Education'])
        print("Please choose your Cousre by clicking 5")
        self.menu()

    def Paper(self):
        print("Choose the paper you want to write")
        user_data=self.users[self.current_user]
        user_data['paper']={}
        # Paper_fields=['Data Science ','Ai','Machine Learning','Deep Learning','Cloud Computing','Maths','Physics','Chemistry']
        Paper_input=input("""
                          Choose your Paper: 
                          1.For Data Science press 1 
                          2.For Ai press 2
                          3.For Machine Learning press 3
                          4.For Deep Learning press 4
                          5.For Cloud Computing press 5
                          6.For Maths press 6
                          7.For Physics press 7
                          8.For Chemistry press 8
                          """)
        Paper_options={
            '1':'Data Science',
            '2':'Ai',
            '3':'Machine Learning',
            '4':'Deep Learning',
            '5':'Cloud Computing',
            '6':'Maths',
            '7':'Physics',
            '8':'Chemistry'
        }
        if Paper_input in Paper_options:
            selected_paper=Paper_options[Paper_input]
            user_data['paper']['selected_paper']=selected_paper
            print(f"You have selected {selected_paper}")
        else:
            print("Invalid input. Please try again.")
            self.Paper()
            return
        
        print('\n Please choose your Exam Center by clicking 6')
        self.menu()

    def Exam_Center(self):
        print("Choosing Exam Center ")
        user_data=self.users[self.current_user]
        user_data['Exam Center']={}
        #AP
        user_data['Exam Center']['AP']={}
        Ap_Exam_center=['kurnool','anatapur','kadapa','Trupati']
        print("\nSelect your preferred Exam Center in AP:")
        for field in Ap_Exam_center:
            value=input(f'do  you  wnat to choose{field}? (yes/no):').lower()
            user_data['Exam Center']['AP'][field]=value
        #TS
        user_data['Exam Center']['TS']={}
        Ts_Exam_center=['Hyderabad','karimnagar','Shamshabbad','Khammam']
        print("\nSelect your preferred Exam Center in TS:")
        for field in Ts_Exam_center:
            value=input(f"Do you wnat to choose {field}? (yes/no):").lower()
            user_data['Exam Center']['TS'][field]=value
            
        print('Exam center Details saved successfully!')
        print("Your Data:",user_data['Exam Center'])
        print("Please choose your Payment option  by clicking 7")
        self.menu()

    def payment(self):
        print("Making Payment ")
        user_data=self.users[self.current_user]
        user_data['Payment']={}
        Payment_type=['UPI','Card','Net Banking']
        print("\nselect you payment Method")
        for feild in Payment_type:
            value=input(f'Do you wnat to use {feild}? (yes/no):').lower()
            if value == 'yes':
                details=input(f"Enter your {feild} details:")
                user_data['Payment'][feild]=details
            else:
                user_data['Payment'][feild]='Not used'
            print('\n Payment  has  succsessfuly done')
            print('Your Data:',user_data['Payment'])
            print('\n Please choose your Application form by clicking 8')
        self.menu()

    def Application_form(self):
        print("Showing Application Form")
        if not self.logined or self.current_user is None:
            print("Please login to see the application form ")
            self.menu()
            return
        user_data=self.users[self.current_user]
        print("\n---- Application Form ----\n")
        
        #Personal
        print('Personal Details:')
        personal_details=user_data.get('Personal',{})
        for key,value in personal_details.items():
            if key == 'Address':
                print(f"Address:{value}")
            else:
                print(f"{key}:{value}")
           
        #Education     
        print('\nEducation Details:')
        education_details=user_data.get('Education',{})
        for level, details in education_details.items():
            print(f"{level} Details:")
            for key, value in details.items():
                print(f"  {key}: {value}")

        #paper 
        print("\nPaper Details:")
        paper_details = user_data.get('paper', {})
        selected_paper = paper_details.get('selected_paper', 'Not selected')
        # for paper in paper_details.items():
        print(f"Selected Paper: {selected_paper}")

        # Exam Center 
        print("\nExam Center Details:")
        exam_center_details = user_data.get('Exam Center', {})
        for state, centers in exam_center_details.items():
            print(f"{state}:")
            for center, selected in centers.items():
                print(f"  {center}: {selected}")

        # Payment 
        print("\nPayment Details:")
        payment_details = user_data.get('Payment', {})
        for method, details in payment_details.items():
            print(f"{method}: {details}")

        #User Info
        print("\nBasic Information:")
        for key, value in user_data.items():
            if key not in ['Personal', 'Education', 'Paper', 'Exam Center', 'Payment']:
                print(f"{key}: {value}")
        self.menu()


if __name__ == "__main__":
    app = JEEMains()

class Employee:
    def __init__(self):
        print("Starting the Excution of the Attributes/Data")
        self.id=158
        self.name="Venkat sai"
        self.salary=100000
        self.designation='Data Scientist'
        print("The exaction of attribute/Data has finished")
    def travel(self,destination):
        print("The Employee is Travelling to :",destination)

#create an obj/instance of the class
vsai=Employee()
print(vsai.name)
print(vsai.id)
print(vsai.salary)
print(vsai.designation)

vsai.travel("USA")
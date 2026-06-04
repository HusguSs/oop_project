class Medicine:
    def __init__(self, name, price, hospital, category, stock):
        self.name = name
        self.price = price
        self.hospital = hospital
        self.category = category
        self.stock = stock

    def use(self):
        print("Medicine used")

    def check_stock(self):
        if self.stock > 0:
            print("Medicine available")
        else:
            print("Medicine not available")




    def show_info(self):
        print("Medicine:", self.name)
        print("Price:", self.price)
        print("Hospital:", self.hospital)
        print("Category:", self.category)
        print("Stock:", self.stock)




class Syrup(Medicine):
    def use(self):
        print("Drink syrup")


class Tablet(Medicine):
    def use(self):
        print("Swallow tablet")


class Patient:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show_info(self):
        print("Patient:", self.name)
        print("Age:", self.age)

    def recommend_medicine(self):
        if self.age < 12:
            print(self.name, "should use syrup medicines")
        else:
            print(self.name, "can use tablet medicines")










medicine1 = Syrup("Paracetamol", 25, "Lodz Hospital", "Child", 15)
medicine2 = Tablet("Anargin", 20, "Lodz Hospital", "Adult", 8)
medicine3 = Tablet("Dimidrol", 18, "Lodz Hospital", "Adult", 0)
medicine_list = [medicine1, medicine2, medicine3]

patient1 = Patient("Kevin", 8)
patient2 = Patient("Sami", 25)

patient_list = [patient1, patient2]


for medicine in medicine_list:
    medicine.show_info()

    medicine.use()

    medicine.check_stock()

    if medicine.stock == 0:
        print("Out of stock")

    print()






for patient in patient_list:
    patient.show_info()
    print()

for patient in patient_list:
    patient.recommend_medicine()



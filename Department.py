from Tax import Tax
from Staff import Staff

class Department:
    def __init__(self, name=None) -> None:
        self.name = name
        self.__staffs = []

    def addStaff(self, staff):
        self.__staffs.append(staff)

    def totalIncome(self):
        total_income = 0
        
        for staff in self.staffs:
            total_income += staff.yearIncome()
            
        return total_income


    def totalTax(self):
        total_tax = 0
        for staff in self.staffs:
            total_tax += staff.calculateTax(staff.yearIncome())
        return total_tax

    def averageIncome(self):
        if len(self.staffs) == 0:
            return 0
        avg_income = self.totalIncome() / len(self.staffs)
        return avg_income

    def averageTax(self):
        if len(self.staffs) == 0:
            return 0
        avg_tax = self.totalTax() / len(self.staffs)
        return avg_tax

    def displayResults(self):
        if self.name:
            print(f"Department: {self.name}")
        
        print(f"Total Income {self.totalIncome()} Average Income {self.averageIncome()}")
        print(f"Total Tax {self.totalTax()} Average Tax {self.averageTax()}")
        
        for staff in self.staffs:
            print(f"{staff.name} - Annual Income: {staff.yearIncome()} Baht - Tax to Pay: {staff.calculateTax(staff.yearIncome())} Baht")

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        self.__name = value

    @property
    def staffs(self):
        return self.__staffs

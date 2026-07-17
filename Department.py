from Tax import Tax
from Staff import Staff

class Department:
    def __init__(self, name=None) -> None:
        self.name = name
        self.__staffs = []

    def addStaff(self, staff):
        self.__staffs.append(staff)


    def calculateTotals(self):
        total_income = 0
        
        for staff in self.__staffs:
            total_income += staff.yearIncome()
            
        return total_income

    def calculateAverages(self):
        total_income = self.calculateTotals() 
        total_tax = 0
        count = len(self.__staffs)

        if count == 0:
            return 0, 0
            

        for staff in self.__staffs:
            total_tax += staff.calculateTax(staff.yearIncome())
            
        avg_income = total_income / count
        avg_tax = total_tax / count
        return avg_income, avg_tax

    def displayResults(self):
        if self.name:
            print(f"Department: {self.name}")
        
        for staff in self.__staffs:
            print(f"{staff.name} - Annual Income: {staff.yearIncome()} Baht - Tax to Pay: {staff.calculateTax(staff.yearIncome())} Baht")

        total_income = self.calculateTotals()
        

        total_tax = 0
        for staff in self.__staffs:
            total_tax += staff.calculateTax(staff.yearIncome())
            
        avg_income, avg_tax = self.calculateAverages()
        
        print(f"Total Annual Income: {total_income} Baht")
        print(f"Average Annual Income: {avg_income} Baht")
        print(f"Total Tax to Pay: {total_tax} Baht")
        print(f"Average Tax to Pay: {avg_tax} Baht")

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        self.__name = value

    @property
    def staffs(self):
        return self.__staffs
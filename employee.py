from abc import ABC, abstractmethod
class Employee(ABC):
    def __init__(self, emp_id, name, department,
                 designation, joiningdate, location):

        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.designation = designation
        self.joiningdate = joiningdate
        self.location = location

    @abstractmethod
    def salarycalc(self):
        pass


class fullTimeEmployee(Employee):

    def __init__(self, emp_id, name, department,
                 designation, joiningdate, location,
                 basic, hra, special):

        super().__init__(
            emp_id, name, department,
            designation, joiningdate, location
        )

        self.__basic = basic
        self.__hra = hra
        self.__special = special

    def salarycalc(self):

        gross = (
            self.__basic +
            self.__hra +
            self.__special
        )

        return gross
    @property
    def basic(self):
        return self.__basic

    @property
    def hra(self):
        return self.__hra

    @property
    def special(self):
        return self.__special


class contractEmployee(Employee):

    def __init__(self, emp_id, name, department,
                 designation, joiningdate, location,
                 basic, hra, special, location_allowance):

        super().__init__(
            emp_id, name, department,
            designation, joiningdate, location
        )

        self.__basic = basic
        self.__hra = hra
        self.__special = special
        self.__location_allowance = location_allowance

    def salarycalc(self):

        gross = (
            self.__basic +
            self.__hra +
            self.__special +
            self.__location_allowance
        )

        return gross
    @property
    def basic(self):
        return self.__basic

    @property
    def hra(self):
        return self.__hra

    @property
    def special(self):
        return self.__special

    @property
    def location_allowance(self):
        return self.__location_allowance

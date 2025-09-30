from abc import ABC

class Zodiac(ABC):

    def __init__(self,name,months,element,information,fun_fact):
        self.name=name
        self.months=months
        self.element=element
        self.information=information
        self.fun_fact=fun_fact
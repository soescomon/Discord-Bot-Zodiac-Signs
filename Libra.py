from zodiac_signs import Zodiac
class Libra(Zodiac):
    def __init__(self):
        super().__init__('Libra',
                         'September 23 to October 22',
                         'Air',
                         'Libras are renowned for their captivating charm, quality elegance, and diplomatic spirit. This sign is symbolized by the scale of balance. Their natural inclination towards justice makes them excellent mediators and friends who are always willing to see different perspectives',
                         'Libras have a unique ability to blend confidence with empathy, creating an atmosphere of harmony and ease around them'
                        )
    def __str__(self):
        return (f'Your sign is {self.name} and you were born between {self.months}.\n'
                f'Your element is {self.element}.\n'
                f'Some information about your sign: {self.information}.\n'
                f'Fun fact: {self.fun_fact}.'
        )
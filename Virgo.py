from zodiac_signs import Zodiac
class Virgo(Zodiac):
    def __init__(self):
        super().__init__('Virgo',
                         'August 23 to September 22',
                         'Earth',
                         'Virgo is defined by precision, intellect, and incredible, rigorous focus. This sign is recognized for its analytical minds, meticulous attention to detail, and practical approach to life',
                         'Virgos have a natural inclination toward order and efficiency, often thriving in environments where they can bring structure and clarity'
        )
    def __str__(self):
        return (f'Your sign is {self.name} and you were born between {self.months}.\n'
                f'Your element is {self.element}.\n'
                f'Some information about your sign: {self.information}.\n'
                f'Fun fact: {self.fun_fact}.'
        )
from zodiac_signs import Zodiac
class Taurus(Zodiac):
    def __init__(self):
        super().__init__('Taurus',
                         'April 20 to May 20',
                         'Earth',
                         'Taurus have a heightened appreciation for physical pleasures and a deep connection to the senses. They have an innate ability to create a warm and welcoming atmosphere and they have tons of patience, but once they run out of it, it can be pretty explosive',
                         'Taurus are ready to make a lot of sacrifices for the ones they love, as well as to protect them'
                        )

    def __str__(self):
        return (f'Your sign is {self.name} and you were born between {self.months}.\n'
                f'Your element is {self.element}.\n'
                f'Some information about your sign: {self.information}.\n'
                f'Fun fact: {self.fun_fact}.'
        )
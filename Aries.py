from zodiac_signs import Zodiac
class Aries(Zodiac):
    def __init__(self):
        super().__init__('Aries',
                         'March 21 to April 19',
                         'Fire',
                         'Aries are recognized as bold pioneers, leaders, and initiators. Aries are dynamic individuals who exude a unique mix of confidence and enthusiasm, with a vibrant, energetic nature that inspires those around them',
                         'Aries are incredibly loyal friends who pride themselves on their positivity and bravery'
                        )
    def __str__(self):
        return (f'Your sign is {self.name} and you were born between {self.months}.\n'
                f'Your element is {self.element}.\n'
                f'Some information about your sign: {self.information}.\n'
                f'Fun fact: {self.fun_fact}.'
        )
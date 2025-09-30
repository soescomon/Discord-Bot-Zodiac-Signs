from zodiac_signs import Zodiac
class Cancer(Zodiac):
    def __init__(self):
        super().__init__('Cancer',
                         'June 21 to July 22',
                         'Water',
                         'Cancers are renowned for their empathetic nature and strong intuition, making them deeply compassionate and understanding individuals. Cancers have an innate ability to connect with others on an emotional level, providing comfort and support in times of need',
                         'Cancers are natural caregivers, always ready to offer a listening ear or a shoulder to cry on'
                        )

    def __str__(self):
        return (f'Your sign is {self.name} and you were born between {self.months}.\n'
                f'Your element is {self.element}.\n'
                f'Some information about your sign: {self.information}.\n'
                f'Fun fact: {self.fun_fact}.'
        )
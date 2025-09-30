from zodiac_signs import Zodiac
class Sagittarius(Zodiac):
    def __init__(self):
        super().__init__('Sagittarius',
                         'November 22 to December 21',
                         'Fire',
                         'Sagittarius is known for its adventurous spirit and boundless curiosity. People born under this sign are natural wanderers, always seeking knowledge, experiences, and deeper understanding',
                         'Their open mind and philosophical view motivate them to wander around the world in search of the meaning of life'
                        )
    def __str__(self):
        return (f'Your sign is {self.name} and you were born between {self.months}.\n'
                f'Your element is {self.element}.\n'
                f'Some information about your sign: {self.information}.\n'
                f'Fun fact: {self.fun_fact}.'
        )
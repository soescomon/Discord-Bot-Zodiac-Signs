from zodiac_signs import Zodiac
class Gemini(Zodiac):
    def __init__(self):
        super().__init__('Gemini',
                         'May 21 to June 20',
                         'Air',
                         'Geminis thrive on intellectual stimulation and are known for their sharp minds, eloquent communication skills, and extraordinary humor. Geminis have a natural ability to adapt to any situation, effortlessly switching between different social circles and conversations',
                         'They are known for their dual nature (they’re the twins, after all), which allows them to see multiple perspectives'
                        )

    def __str__(self):
        return (f'Your sign is {self.name} and you were born between {self.months}.\n'
                f'Your element is {self.element}.\n'
                f'Some information about your sign: {self.information}.\n'
                f'Fun fact: {self.fun_fact}.'
        )
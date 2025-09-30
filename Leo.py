from zodiac_signs import Zodiac
class Leo(Zodiac):
    def __init__(self):
        super().__init__('Leo',
                         'July 23 to August 22',
                         'Fire',
                         'Leos are recognized for their radiant charisma, natural leadership abilities, and effortless theatrically. They are dramatic, creative, self-confident, dominant and extremely difficult to resist, able to achieve anything they want to in any area of life they commit to and, they are represented by the lion',
                         'They love receiving attention and adoration from others because they are made to shine'
                        )

    def __str__(self):
        return (f'Your sign is {self.name} and you were born between {self.months}.\n'
                f'Your element is {self.element}.\n'
                f'Some information about your sign: {self.information}.\n'
                f'Fun fact: {self.fun_fact}.'
        )
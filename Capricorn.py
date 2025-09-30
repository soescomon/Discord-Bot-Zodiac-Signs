from zodiac_signs import Zodiac
class Capricorn(Zodiac):
    def __init__(self):
        super().__init__('Capricorn',
                         'December 22 to January 19',
                         'Earth',
                         'Capricorns are known to be extremely hardworking visionaries, leaders, and trailblazers. Capricorns are incredibly gracious friends who pride themselves on honesty and loyalty.',
                         'Capricorns have a grounded, practical spirit that makes people feel comfortable in their presence. Although they are very selective about who they let into their lives'
                        )

    def __str__(self):
        return (f'Your sign is {self.name} and you were born between {self.months}.\n'
                f'Your element is {self.element}.\n'
                f'Some information about your sign: {self.information}.\n'
                f'Fun fact: {self.fun_fact}.'
        )
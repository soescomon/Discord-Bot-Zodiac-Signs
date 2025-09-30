from zodiac_signs import Zodiac
class Aquarius(Zodiac):
    def __init__(self):
        super().__init__('Aquarius',
                         'January 20 to February 18',
                         'Aire',
                         'Aquarius has a reputation for being eccentric, unique, and marching to the beat of their own drum—as well as being cold, aloof, and somewhat detached. They are deep thinkers and highly intellectual people who love to fight for idealistic causes',
                         f'Aquarius representatives have a deep need to have some time alone and away from everything in order to restore power'
                        )

    def __str__(self):
        return (f'Your sign is {self.name} and you were born between {self.months}.\n'
                f'Your element is {self.element}.\n'
                f'Some information about your sign: {self.information}.\n'
                f'Fun fact: {self.fun_fact}.'
        )
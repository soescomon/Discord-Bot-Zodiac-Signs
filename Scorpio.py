from zodiac_signs import Zodiac
class Scorpio(Zodiac):
    def __init__(self):
        super().__init__('Scorpio',
                         'October 23 to November 21',
                         'Water',
                         'Scorpios are known for their intense passion, magnetic presence, and unyielding determination.  They are great leaders and guides, Scorpios are resourceful, dedicated and fearless when there is challenge to be overcome',
                         'They will hold on to other people’s secrets, even when they aren’t very fond of them to begin with and do anything they can for those they tie themselves to'
                        )
    def __str__(self):
        return (f'Your sign is {self.name} and you were born between {self.months}.\n'
                f'Your element is {self.element}.\n'
                f'Some information about your sign: {self.information}.\n'
                f'Fun fact: {self.fun_fact}.'
        )
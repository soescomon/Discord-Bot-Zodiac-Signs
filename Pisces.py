from zodiac_signs import Zodiac
class Pisces(Zodiac):
    def __init__(self):
        super().__init__('Pisces',
                         'February 19 to March 20',
                         'Water',
                         'Pisces are known for their dreamy nature, deep empathy, and artistic flair. Pisces have an uncanny ability to tune into the emotions of others, often knowing what people need before they even say it, making them effortless trend-setters who are always ahead of the curve',
                         'Their artistic nature often means Pisces works in creative roles such as marketing, writing, and music'
        )
    def __str__(self):
        return (f'Your sign is {self.name} and you were born between {self.months}.\n'
                f'Your element is {self.element}.\n'
                f'Some information about your sign: {self.information}.\n'
                f'Fun fact: {self.fun_fact}.'
        )
def main():
    person1=Pisces()
    print(person1)
if __name__=='__main__':
    main()


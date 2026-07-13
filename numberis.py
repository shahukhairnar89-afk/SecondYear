class Numbers2Words:
 """
    Author = Shahu Khairnar
    Created on JUl-13 12:03
    Description - nUMBER TO WORD CONVERTOR
 """

numbers = ['Zero','One','Two','Three','Four','Five','Six','Seven','Eight','Nine']
ls = input('Enter THe Number')
for x in ls:
            print (numbers[int(x)],end = " ")


def input_numbers(self):
            self.ls= input


def convert_to_words(self):
            self.input_number()
            for x in self.ls:
                if __name__ == "__main__":
                    obj = Numbers2Words()
                    obj = convert_to_words()
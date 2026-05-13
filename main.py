#12-misol
class Kino:
    def __init__(self, nomi, reyting):
        self.nomi = nomi
        self.reyting = reyting
        self.__reyting = reyting

    def baho_qosh(self, baho):
        self.__reyting += baho

    def info(self):
        print(f"nomi: {self.nomi}")
        print(f"reyting: {self.__reyting}")

k1 = Kino("Onalar Jannat oyogi ostida", "120 000 000")
k1.info()

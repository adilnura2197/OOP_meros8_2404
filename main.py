class Sportchi:
    def __init__(self, ism):
        self.ism = ism

    def oyin(self):
        print("O‘ynayapti", end="")

class Futbolchi(Sportchi):
    def oyin(self):
        super().oyin()
        print(", Futbol o‘ynayapti")


s1 = Sportchi("Ali")
f1 = Futbolchi("Ronaldo")

s1.oyin()
f1.oyin()

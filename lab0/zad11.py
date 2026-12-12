class KontoBankowe:
   def __init__(self,wlasciciel,saldo=0):
      self.wlasciciel=wlasciciel
      self.saldo=saldo
      self.historia=[]
   def wplac(self, kwota):
        if kwota<=0:
         raise ValueError
        self.historia.append(f"wpłata {kwota}")
        self.saldo+=kwota
        return self.saldo
   def wyplac(self, kwota):
      if self.saldo-kwota<0:
         raise ValueError
      self.historia.append(f"wypłata {kwota}")
      self.saldo-=kwota
      return self.saldo
   def __str__(self):
      return f"{self.wlasciciel}: {self.saldo} zł"


k = KontoBankowe("Ola")
assert k.saldo == 0
k.wplac(100)
k.wyplac(30)
assert k.saldo == 70
assert k.historia == ["wpłata 100", "wypłata 30"]
assert str(k) == "Ola: 70 zł"
try:
    k.wyplac(1000)
    assert False, "Powinien być ValueError przy braku środków"
except ValueError:
    pass
assert k.saldo == 70
try:
    k.wplac(-5)
    assert False, "Powinien być ValueError przy ujemnej wpłacie"
except ValueError:
    pass
assert KontoBankowe("Kuba", 50).saldo == 50
print("✅ Wszystkie testy zaliczone!")
     
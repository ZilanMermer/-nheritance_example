class Animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species

    def ses_cikar(self):
        print("Bu hayvan bir ses çıkarıyor.")

# Animal sınıfından miras alan alt sınıf
class VashiHayvanlar(Animal):
    def __init__(self, name, species, tehlike_seviyesi):
        # Üst sınıfın özelliklerini devralıyoruz
        super().__init__(name, species)
        # Bu sınıfa özel yeni bir özellik ekliyoruz
        self.tehlike_seviyesi = tehlike_seviyesi

    # Üst sınıftaki metodu bu sınıfa özel olarak değiştiriyoruz (Polymorphism)
    def ses_cikar(self):
        print(f"{self.name} kükrüyor! (Tehlike Seviyesi: {self.tehlike_seviyesi})")

    def avlan(self):
        print(f"{self.name} şu an avlanıyor...")

# Kullanım:
aslan = VashiHayvanlar("Aslan", "Memeli", "Yüksek")

print(f"Adı: {aslan.name}")
print(f"Türü: {aslan.species}")
aslan.ses_cikar()
aslan.avlan()

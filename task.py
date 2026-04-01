# კოსმოსური ფლოტის მართვის სისტემა
# ინსტრუქცია: შეავსე გამოტოვებული ადგილები (# TODO), რომ ააწყო სისტემა.

class Spaceship:
    """ეს არის მშობელი (Base) კლასი ყველა ტიპის ხომალდისთვის"""
    def __init__(self, name, fuel):
        self.name = name
        self.fuel = fuel

    def report_status(self):
        print(f"ხომალდი: {self.name} | საწვავი: {self.fuel}%")

    def travel(self, distance):
        fuel_needed = distance * 0.5
        if self.fuel >= fuel_needed:
            self.fuel -= fuel_needed
            print(f"{self.name} გაფრინდა {distance} სინათლის წლით.")
        else:
            print(f"{self.name}-ს არ აქვს საკმარისი საწვავი!")


# --- ნაბიჯი 1: საბრძოლო ხომალდი ---
# TODO: შექმენი კლასი 'BattleShip' (შეცვალეთ test კლასი), რომელიც მემკვიდრეობითობას მიიღებს 'Spaceship'-ისგან
class test:
    def __init__(self, name, fuel, weapons_power):
        # TODO: გამოიყენე super() ფუნქცია, რომ მშობელი კლასის ინიციალიზაცია მოახდინო (ბოლოს წაშალეთ pass)
       pass

    def attack(self):
        # TODO: თუ საწვავი მეტია 10-ზე, შეასრულე შეტევა (დახარჯე 10 საწვავი)
        # წინააღმდეგ შემთხვევაში გამოიტანე შეტყობინება ენერგიის ნაკლებობაზე (ბოლოს წაშალეთ pass)
        pass


# --- ნაბიჯი 2: სატვირთო ხომალდი ---
# TODO: დაასრულე CargoShip კლასი
class CargoShip(Spaceship):
    def __init__(self, name, fuel, capacity):
        super().__init__(name, fuel)
        self.capacity = capacity
        self.cargo_weight = 0

    def load_cargo(self, weight):
        # TODO: შეამოწმე, გადააჭარბებს თუ არა ახალი ტვირთი 'capacity'-ს
        # თუ არა - დაამატე cargo_weight-ში, თუ კი - დაბლოკე მოქმედება (ბოლოს წაშალეთ pass)
        pass


# --- ნაბიჯი 3: ჰიბრიდული ხომალდი (Multiple Inheritance) ---
# ეს ხომალდი არის ერთდროულად საბრძოლოც და სატვირთოც.
class HybridShip(BattleShip, CargoShip):
    def __init__(self, name, fuel, weapons, capacity):
        # TODO: მოახდინე ორივე მშობელი კლასის ინიციალიზაცია (ბოლოს წაშალეთ pass)
        pass 

    def cargo_powered_attack(self):
        if self.cargo_weight >= 20:
            boosted_damage = self.weapons_power * 2
            self.cargo_weight -= 20
            print(f"{self.name} იყენებს საბრძოლო მასალას ტვირთიდან!")
            print(f"სუპერ შეტევა! ზიანი: {boosted_damage}")
        else:
            print(f"{self.name}: არ არის საკმარისი რესურსი სუპერ შეტევისთვის.")


# --- ნაბიჯი 4: აკადემიის გამოცდა ---
print("--- ფლოტის ტესტირება იწყება ---")

# TODO: შექმენი 'BattleShip' სახელით "Ares", 80 საწვავით და 50 შეტევის ძალით და გამოიძახეთ ამ ობიექტზე report_status()და attack() მეთოდები

# TODO: შექმენი 'HybridShip' სახელით "Odyssey", 100 საწვავით, 40 იარაღით და 200 ტევადობით და გამოიძახეთ ამ ობიექტზე load_cargo(50), cargo_powered_attack() da report_status() მეთოდები

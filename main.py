class Rocket:
    def __init__(self,rocket,fuel):
        self.rocket=rocket
        self.fuel=fuel
    def rocket_model(self):
        if self.rocket=='TechS v1':
            print(f'{self.rocket} rocket Fuel:  {self.fuel}. Ready to launch!')
        elif self.rocket=='TechS v2':
            print(f'{self.rocket} rocket Fuel: {self.fuel}. Ready to launch!')
        else :
            print("Choose the correct rocket model!")


class Mission:
    def __init__(self,dest,rocket,fuel,dis):
        self.dest=dest
        self.rocket=rocket
        self.fuel=fuel
        self.dis=dis
    def launch_rocket(self):
        print(f"\nTechS Mission Control\n\n {self.rocket} launched for planet {self.dest}.\nFuel:{self.fuel}\nRocket status: In progress...")
        while self.dis>0 and self.fuel>0:
            self.fuel-=500
            if self.dest=='Kepler-22-B':
                self.dis-=250000000000
            else :
                self.dis-=2500000
            print(f"Remaining fuel: {self.fuel} | Remaining distance: {self.dis}")

        if self.dis<=0 and self.fuel>0:
            print(f'The rocket {self.rocket} landed succesfuly on planet {self.dest}! MISSION SUCCESFUL!')
        elif self.dis>0 and self.fuel<=0:
            print(f'The rocket {self.rocket} crashed! MISSION FAILED!')
        elif self.dis<=0 and self.fuel<=0:
            print(f'The rocket {self.rocket} landed succesfuly on planet {self.dest}! MISSION SUCCESFUL!')

rocket=input("Enter which rocket you choose?\n1. TechS v1\n2. TechS v2\nv1 or v2? ")
if rocket=='v1':
    rocket="TechS v1"
elif rocket=='v2':
    rocket="TechS v2"

dest=input("Enter you planet(Mars,Jupiter,Saturn,Kepler-22-B): ")

if dest=="Mars":
    dis=10000000
    fuel=5000
elif dest=="Jupiter":
    dis=50000000
    fuel=50000
elif dest=="Saturn":
    dis=75000000
    fuel=500000
elif dest=="Kepler-22-B":
    dis=5000000000000
    fuel=50000000


r=Rocket(rocket,fuel)
r.rocket_model()
m=Mission(dest,rocket,fuel,dis)
m.launch_rocket()

    



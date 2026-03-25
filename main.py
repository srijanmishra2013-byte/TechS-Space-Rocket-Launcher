
class Rocket:
    def __init__(self,rocket,fuel):
        self.rocket=rocket
        self.fuel=fuel
    def rocket_model(self):
        if self.rocket=='TechS v1':
            print(f'{self.rocket} rocket status: {self.fuel}. Ready to launch!')
        elif self.rocket=='TechS v2':
            print(f'{self.rocket} rocket status: {self.fuel}. Ready to launch!')
        else :
            print("Choose the correct rocket model!")


class Mission:
    def __init__(self,dest,rocket,fuel):
        self.dest=dest
        self.rocket=rocket
        self.fuel=fuel
    def launch_rocket(self):
        print(f"TechS Mission Control...\n{self.rocket} launched for planet {self.dest}.\nFuel:{self.fuel}\nRocket status: In progress...")
rocket=input("Enter which rocket you choose?\n1. TechS v1\n2. TechS v2\nv1 or v2? ")
if rocket=='v1':
    rocket="TechS v1"
elif rocket=='v2':
    rocket="TechS v2"

dest=input("Enter you planet(Mars,Jupiter,Saturn,Kepler-22-B): ")

r=Rocket(rocket,5000)
r.rocket_model()
m=Mission(dest,rocket,5000)
m.launch_rocket()

    



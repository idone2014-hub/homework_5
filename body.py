class Body:

    def __init__(self, mass, specific_heat, temperature):
        if mass <= 0:
            print("Mass must be greater than 0")
        if specific_heat <= 0:
            print("Specific heat must be greater than 0")
        if temperature < 0:
            print("Temperature must be 0 or above")

        self.mass = mass
        self.specific_heat = specific_heat
        self.temperature = temperature

    def add_heat(self, heat):
        delta_t = heat / (self.mass * self.specific_heat)
        self.temperature = self.temperature + delta_t
        return self.temperature


if __name__ == "__main__":
    body = Body(100, 0.15, 200)

    t1 = body.add_heat(20)
    print(t1)

    t2 = body.add_heat(-40)
    print(t2)
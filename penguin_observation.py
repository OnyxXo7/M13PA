# penguin_observation.py
# Derived class for detailed Palmer Penguin observations

from penguin import Penguin


class PenguinObservation(Penguin):
    

    def __init__(self, sample_number, species,
                 body_mass, bill_length, bill_depth):
        Penguin.__init__(self, sample_number, species, body_mass)
        self.bill_length = bill_length
        self.bill_depth = bill_depth

    def display_info(self):
        Penguin.display_info(self)
        print(f"Bill length: {self.bill_length:.1f} mm")
        print(f"Bill depth: {self.bill_depth:.1f} mm")
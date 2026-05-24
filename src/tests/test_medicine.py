from src.main import Syrup, Tablet


medicine1 = Syrup("Paracetamol", 25, "Lodz Hospital", "Child", 15)
medicine2 = Tablet("Anargin", 20, "Lodz Hospital", "Adult", 8)


assert medicine1.name == "Paracetamol"
assert medicine1.category == "Child"

assert medicine2.price == 20
assert medicine2.stock == 8

print("All tests passed")
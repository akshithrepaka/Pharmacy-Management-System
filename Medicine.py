class Medicine:
    def __init__(self, NDC, name, quantity, used_for, cost):
        self.NDC = NDC
        self.name = name  # name of the drug
        self.quantity = quantity
        self.used_for = used_for
        self.cost = cost

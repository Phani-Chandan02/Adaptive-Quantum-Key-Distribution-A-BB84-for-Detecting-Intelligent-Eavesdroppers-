import random

class AdaptiveController:

    def __init__(self):
        self.bias = 0.5

    def choose_basis(self):
        return 1 if random.random() < self.bias else 0

    def update(self, error_rate):

        if error_rate > 0.2:
            self.bias = min(0.9, self.bias + 0.1)
        else:
            self.bias = max(0.5, self.bias - 0.05)
import random

class SmartEve:

    def __init__(self):
        self.attack_type = random.choice(
            ["intercept", "partial", "noise"]
        )
        self.skill = 0.5   # learning level

    def intercept(self, bit, basis):

        if self.attack_type == "intercept":
            if random.random() < 0.5 + self.skill/2:
                bit = random.randint(0,1)

        elif self.attack_type == "partial":
            if random.random() < 0.2 + self.skill/5:
                bit = 1 - bit

        elif self.attack_type == "noise":
            if random.random() < 0.1 + self.skill/10:
                bit = random.randint(0,1)

        return bit

    def learn(self, error_rate):
        """
        Eve adapts based on success.
        Lower error → she improves stealth.
        Higher error → she becomes aggressive.
        """
        self.skill = min(0.9, self.skill + (0.3 - error_rate)*0.1)
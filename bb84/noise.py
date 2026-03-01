import random

def channel_noise(bit, noise_level=0.05):
    if random.random() < noise_level:
        return 1 - bit
    return bit
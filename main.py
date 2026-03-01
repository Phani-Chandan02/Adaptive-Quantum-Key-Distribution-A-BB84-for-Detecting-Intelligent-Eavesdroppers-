import random
import numpy as np
import matplotlib.pyplot as plt

from bb84.core import prepare_qubit, measure_qubit
from bb84.eve import SmartEve
from bb84.adaptive import AdaptiveController
from bb84.noise import channel_noise


def run_round(n_bits=200, noise=0.02):

    eve = SmartEve()
    controller = AdaptiveController()

    errors = 0
    matched = 0

    for _ in range(n_bits):

        alice_bit = random.randint(0,1)
        alice_basis = controller.choose_basis()

        # Eve attack
        attacked_bit = eve.intercept(alice_bit, alice_basis)

        # Channel noise
        attacked_bit = channel_noise(attacked_bit, noise)

        qc = prepare_qubit(attacked_bit, alice_basis)

        bob_basis = random.randint(0,1)
        bob_bit = measure_qubit(qc, bob_basis)

        if alice_basis == bob_basis:
            matched += 1
            if bob_bit != alice_bit:
                errors += 1

    error_rate = errors / max(1, matched)

    controller.update(error_rate)
    eve.learn(error_rate)

    return error_rate, matched
from hybrid_crypto.aes_layer import encrypt_message, decrypt_message

def real_message_demo():

    message = "Attack at Dawn"

    key_bits = [random.randint(0,255) for _ in range(32)]
    key = bytes(key_bits[:16])

    nonce, cipher = encrypt_message(key, message)
    plain = decrypt_message(key, nonce, cipher)

    print("\nEncrypted Message:", cipher)
    print("Decrypted Message:", plain)
    
def experiment(rounds=10):

    error_list = []
    key_list = []

    for r in range(rounds):
        e,k = run_round()
        error_list.append(e)
        key_list.append(k)

        print(f"Round {r+1}: Error={e:.3f}, KeyLen={k}")

    return error_list, key_list

def multi_user_network():

    print("\n--- Military Network Simulation ---")

    hq_key_error, _ = run_round()
    drone_key_error, _ = run_round()
    soldier_key_error, _ = run_round()

    avg_error = (hq_key_error +
                 drone_key_error +
                 soldier_key_error) / 3

    print("Network Security Error Rate:", avg_error)

    if avg_error > 0.3:
        print("⚠ Network Under Attack")
    else:
        print("✅ Secure Communication")
        
 
def plot_results(errors, keys):

    plt.figure()
    plt.plot(errors)
    plt.title("Adaptive BB84 Error Rate Over Time")
    plt.xlabel("Round")
    plt.ylabel("Error Rate")
    plt.show()

    plt.figure()
    plt.plot(keys)
    plt.title("Secure Key Length Per Round")
    plt.xlabel("Round")
    plt.ylabel("Key Bits")
    plt.show()
        
if __name__ == "__main__":
    errors, keys = experiment()
    multi_user_network()
    real_message_demo()
    plot_results(errors, keys)
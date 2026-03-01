import random
from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer
backend = Aer.get_backend("aer_simulator")

def prepare_qubit(bit, basis):
    qc = QuantumCircuit(1,1)

    if bit == 1:
        qc.x(0)

    if basis == 1:
        qc.h(0)

    qc.measure(0,0)
    return qc

def measure_qubit(qc, basis):
    if basis == 1:
        qc.h(0)

    job = backend.run(transpile(qc, backend), shots=1)
    counts = job.result().get_counts()
    return int(list(counts.keys())[0])
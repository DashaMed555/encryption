from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler

def oracle(qc):
    qc.x(1)
    qc.ccz(0, 1, 2)
    qc.x(1)

def iter(qc):
    oracle(qc)
    qc.barrier()

    qc.h(0)
    qc.h(1)
    qc.h(2)
    qc.x(0)
    qc.x(1)
    qc.x(2)
    qc.barrier()

    qc.ccz(0, 1, 2)
    qc.barrier()

    qc.x(0)
    qc.x(1)
    qc.x(2)
    qc.h(0)
    qc.h(1)
    qc.h(2)

def main():
    qc = QuantumCircuit(3)

    qc.h(0)
    qc.h(1)
    qc.h(2)
    qc.barrier()

    iter(qc)
    iter(qc)

    qc_measured = qc.measure_all(inplace=False)
    # qc.measure(0, 1)

    sampler = StatevectorSampler()
    job_qc = sampler.run([qc_measured], shots=1000)
    # job_qc = sampler.run([qc], shots=1000)
    result_qc = job_qc.result()
    print(f" > Counts: {result_qc[0].data['meas'].get_counts()}")
    probs = {key: value / 1000 * 100 for key, value in result_qc[0].data['meas'].get_counts().items()}
    print(f"Probs: {probs}")

    print(qc.draw())


if __name__ == '__main__':
    main()

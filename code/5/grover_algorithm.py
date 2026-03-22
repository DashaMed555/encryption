from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler

def fi_plus(qc):
    qc.h(2)
    qc.cx(2, 3)

def fi_minus(qc):
    qc.h(2)
    qc.cx(2, 3)

def oracle_1(qc):
    qc.ccx(0, 1, 2)

def oracle_2(qc):
    pass

def bob(qc):
    pass

def main():
    qc = QuantumCircuit(3)

    qc.x(2)
    qc.barrier()

    qc.h(0)
    qc.h(1)
    qc.h(2)
    qc.barrier()

    qc.ccx(0, 1, 2) # oracle
    qc.barrier()

    qc.h(0)
    qc.h(1)
    qc.x(0)
    qc.x(1)
    qc.barrier()

    oracle_1(qc)
    qc.barrier()

    qc.x(0)
    qc.x(1)
    qc.h(0)
    qc.h(1)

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

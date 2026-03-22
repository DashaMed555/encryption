from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler

def oracle_1(qc):
    qc.cx(1, 2)
    qc.cz(0, 2)

def oracle_2(qc):
    qc.x(1)
    qc.cx(1, 2)
    qc.cz(0, 2)

def main():
    qc = QuantumCircuit(3)

    # qc.x(0)
    # qc.barrier()

    qc.h(1)
    qc.cx(1, 2)

    qc.x(2) # 2 case

    qc.barrier()
    qc.cx(0, 1)
    qc.h(0)
    qc.barrier()
    # oracle_1(qc)
    oracle_2(qc)

    qc_measured = qc.measure_all(inplace=False)
    # qc_measured = qc.measure(2, inplace=False)

    sampler = StatevectorSampler()
    job_qc = sampler.run([qc_measured], shots=1000)
    result_qc = job_qc.result()
    print(f" > Counts: {result_qc[0].data['meas'].get_counts()}")

    print(qc.draw())


if __name__ == '__main__':
    main()


# 000
# (00)0 + (11)1
# (11)0 + (00)1





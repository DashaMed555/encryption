from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler

def fi_plus(qc):
    qc.h(2)
    qc.cx(2, 3)

def fi_minus(qc):
    qc.h(2)
    qc.cx(2, 3)

def oracle_1(qc):
    qc.cx(1, 2)
    qc.cz(0, 2)

def oracle_2(qc):
    pass

def bob(qc):
    qc.cx(2, 3)
    qc.h(2)

def main():
    qc = QuantumCircuit(4)

    # qc.x(0)
    # qc.x(1)
    # qc.barrier()

    fi_plus(qc)
    qc.barrier()

    oracle_1(qc)
    qc.barrier()

    bob(qc)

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





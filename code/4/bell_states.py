from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler

qc00_11_p = QuantumCircuit(2)
qc00_11_p.h(0)
qc00_11_p.cx(0, 1)

qc00_11_p_measured = qc00_11_p.measure_all(inplace=False)

sampler = StatevectorSampler()
job_qc00_11_p = sampler.run([qc00_11_p_measured], shots=1000)
result_qc00_11_p = job_qc00_11_p.result()
print(f" > Counts: {result_qc00_11_p[0].data['meas'].get_counts()}")

print(qc00_11_p.draw())

# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

qc01_10_p = QuantumCircuit(2)
qc01_10_p.h(1)
qc01_10_p.cx(1, 0)
qc01_10_p.x(1)

qc01_10_p_measured = qc01_10_p.measure_all(inplace=False)

sampler = StatevectorSampler()
job_qc01_10_p = sampler.run([qc01_10_p_measured], shots=1000)
result_qc01_10_p = job_qc01_10_p.result()
print(f" > Counts: {result_qc01_10_p[0].data['meas'].get_counts()}")

print(qc01_10_p.draw())

# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

qc00_11_n = QuantumCircuit(2)
qc00_11_n.x(1)
qc00_11_n.h(1)
qc00_11_n.cx(1, 0)

qc00_11_n_measured = qc00_11_n.measure_all(inplace=False)

sampler = StatevectorSampler()
job_qc00_11_n = sampler.run([qc00_11_n_measured], shots=1000)
result_qc00_11_n = job_qc00_11_n.result()
print(f" > Counts: {result_qc00_11_n[0].data['meas'].get_counts()}")

print(qc00_11_n.draw())

# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

qc01_10_n = QuantumCircuit(2)
qc01_10_n.x(1)
qc01_10_n.h(1)
qc01_10_n.x(0)
qc01_10_n.z(0)
qc01_10_n.cx(1, 0)

qc01_10_n_measured = qc01_10_n.measure_all(inplace=False)

sampler = StatevectorSampler()
job_qc01_10_n = sampler.run([qc01_10_n_measured], shots=1000)
result_qc01_10_n = job_qc01_10_n.result()
print(f" > Counts: {result_qc01_10_n[0].data['meas'].get_counts()}")

print(qc01_10_n.draw())

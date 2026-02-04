from semana1.aula3.quantumcircuit import QuantumCircuit
from semana1.aula3.quantum_visualizer import QuantumVisualizer

# estado de Bell Phi+

def main():
    circuit = QuantumCircuit(n_qubits = 2)

    circuit.apply_gate("H", 0).apply_cnot(control = 0, target = 1)

    QuantumVisualizer.plot_state(circuit.state, title="Estado de Bell |phi+>")

if __name__ == "__main__":
    main()
from semana1.aula3.quantumstate import QuantumState
from semana1.aula3.gatefactory import GateFactory

class QuantumCircuit:
    """Interface principal para simulacao quantica"""

    def __init__(self, n_qubits: int):
        self.state = QuantumState(n_qubits)
        self.n_qubits = n_qubits        

    def apply_gate(self, gate_name: str, target: int):
        gate_matrix = GateFactory.get_1q_state(gate_name)

        if gate_matrix is None:
            raise ValueError(f"Porta {gate_name} nao suportada.")

        operator = GateFactory.build_operator(gate_matrix, target, self.n_qubits)
        self.state.vector = operator @ self.state.vector
        return self
    

    def apply_cnot(self, control: int, target: int):
        operator = GateFactory.build_cnot(control, target, self.n_qubits)
        self.state.vector = operator @ self.state.vector
        return self
    
    



import numpy as np

class GateFactory:
    """Fabrica de matrizes para portas quanticas"""
    _GATES = {
        "X": np.array([[0, 1], [1, 0]], dtype="complex"),
        "Y": np.array([[0, -1j], [1j, 0]], dtype="complex"),
        "Z": np.array([[1, 0], [0, -1]], dtype="complex"),
        "H": (1 / np.sqrt(2)) * np.array([[1, 1], [1, -1]], dtype="complex"),
    }

    @staticmethod
    def get_1q_gate(name: str) -> np.ndarray:
        return GateFactory._GATES.get(name.upper())

    @staticmethod
    def build_operator(gate_matrix: np.ndarray, target: int, total_qubits: int) -> np.ndarray:
        """constroi a matriz expandida para N qubits usando produto de Kronecker"""
        gates = [np.eye(2, dtype=complex)] * total_qubits
        gates[target] = gate_matrix
        return reduce(np.kron, gates)

    @staticmethod
    def build_cnot(control: int, target: int, total_qubits: int) -> np.ndarray:
        """constroi a matriz CNOT para N qubits"""
        size = 2**total_qubits
        # ajuste de endianness (MSB vs LSB)
        ctrl_bit = total_qubits - 1 - control
        tgt_bit = total_qubits - 1 - target

        u = np.zeros((size, size), dtype = complex)

        for col in range(size):
            row = col ^ (1 << tgt_bit) if (col >> ctrl_bit) & 1 else col
            u[row, col] = 1.0
    
        return u
    


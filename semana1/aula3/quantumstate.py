import numpy as np
import plotly.express as px
from functools import reduce
from typing import Dict, List

class QuantumState:
    """representa o vetor de estado quantico"""
    def __init__(self, n_qubits: int):
        self.n_qubits = n_qubits
        self.size = 2**n_qubits
        self._vector = np.zeros(self.size, dtype=complex)
        self._vector[0] = 1.0 # inicializa em |0 ... 0>
    
    @property
    def vector(self) -> np.ndarray:
        return self._vector
    
    @vector.setter
    def vector(self, new_vector: np.ndarray):
        if new_vector.shape != (self.size, ):
            raise ValueError(f"Dimensao incorreta. Esperado: {self.size}")
        self._vector = new_vector
    
    

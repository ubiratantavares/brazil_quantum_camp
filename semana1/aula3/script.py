import numpy as np
import plotly.express as px
from functools import reduce

def get_op_n_qubits(gate_matrix, target_qubit, total_qubits):
    """Constrói a matriz de operação para N qubits"""
    # 1. Cria lista de Identidades: [I, I, I, ...]
    gates = [np.eye(2, dtype=complex)] * total_qubits

    # 2. Substitui a Identidade no
    # alvo pela porta desejada
    gates[target_qubit] = gate_matrix

    # 3. Faz o kron de tudo: I kron I kron U kron I ...
    # reduce aplica kron acumulativamente na lista
    full_op = reduce(np.kron, gates)

    return full_op


def get_cnot_matrix(n_qubits, control, target):
    """Constrói a matriz CNOT para N qubits item a item."""
    size = 2**n_qubits
    control = n_qubits - 1 - control  # Ajusta índice
    target = n_qubits - 1 - target  # Ajusta índice
    U = np.zeros((size, size), dtype=complex)
    # Itera sobre todos os estados da base (colunas)
    for col in range(size):
        # Verifica se o bit de controle está ativo
        if (col >> control) & 1:
            # Se sim, o destino (linha) é o índice com o bit alvo invertido
            row = col ^ (1 << target)
        else:
            # Se não, o estado não muda
            row = col
        # Define a transição |row><col|
        U[row, col] = 1.0
    return U


def plot(state: np.ndarray, **kwargs):
    """Plota o estado quântico usando Plotly Express."""
    # 1. Preparando os dados
    # flatten(): Transforma matriz (4,1) em array plano (4,)
    raio = np.abs(state.flatten())
    angulo = np.angle(state.flatten())
    # 2. Gerando labels (|00>, |01>...) dinamicamente
    n_qubits = int(np.log2(len(state)))
    estados = [f"|{i:0{n_qubits}b}>" for i in range(len(raio))]
    # 3. Plotando
    # x=Estado, y=Amplitude, color=Fase
    fig = px.bar(x=estados, y=raio, color=angulo, **kwargs)
    return fig

def create_state(n_qubits: int) -> np.ndarray:
    """Cria um estado quântico inicializado no estado |0...0>."""
    # O tamanho do vetor é 2^N
    state = np.zeros(2**n_qubits, dtype=complex)
    # Define a amplitude 1.0 para o estado fundamental |00...0>
    state[0] = 1.0
    return state

def apply_gate(state: np.ndarray, gate_name: str, target: int) -> np.ndarray:
    """Aplica uma porta quântica de um qubit a um estado quântico."""
    # Calcula o número de qubits a partir do tamanho do vetor
    n_qubits = int(np.log2(len(state)))
    # Busca a matriz da porta no dicionário GATES
    gate_matrix = GATES[gate_name]
    # Constrói o operador global (I x I x U x I...)
    op = get_op_n_qubits(gate_matrix, target, n_qubits)
    # Retorna o novo estado (multiplicação matriz-vetor)
    return op @ state

def apply_cnot(state: np.ndarray, control: int, target: int) -> np.ndarray:
    """Aplica a porta CNOT a um estado quântico."""
    n_qubits = int(np.log2(len(state)))
    # Gera a matriz CNOT para o par de qubits especificado
    op = get_cnot_matrix(n_qubits, control, target)
    return op @ state

GATES = {
    "X": np.array([[0, 1], [1, 0]], dtype=complex),
    "Y": np.array([[0, -1j], [1j, 0]], dtype=complex),
    "Z": np.array([[1, 0], [0, -1]], dtype=complex),
    "H": (1 / np.sqrt(2)) * np.array([[1, 1], [1, -1]], dtype=complex),
}

"""
Resolução do Exercício: Base de Bell

Para gerar os quatro estados de Bell, utilizamos combinações de portas de inversão ($X$), 
superposição ($H$) e emaranhamento ($CNOT$):$|\Phi^+\rangle$: Iniciamos em $|00\rangle$, 
aplicamos $H$ no qubit 0 e CNOT(0,1).$|\Phi^-\rangle$: Iniciamos em $|00\rangle$, 
aplicamos $X$ e depois $H$ no qubit 0 (gerando $|-\rangle$), 
seguido de CNOT(0,1).$|\Psi^+\rangle$: Iniciamos em $|00\rangle$, 
aplicamos $X$ no qubit 1 (alvo), $H$ no qubit 0 e CNOT(0,1).$|\Psi^-\rangle$: 
Aplicamos $X$ em ambos, $H$ no qubit 0 e CNOT(0,1).
"""

# Gerando os Estados de Bell
# 1. Phi+ = (|00> + |11>) / sqrt(2)
phi_plus = create_state(2)
phi_plus = apply_gate(phi_plus, "H", 0)
phi_plus = apply_cnot(phi_plus, 0, 1)

# 2. Phi- = (|00> - |11>) / sqrt(2)
phi_minus = create_state(2)
phi_minus = apply_gate(phi_minus, "X", 0)
phi_minus = apply_gate(phi_minus, "H", 0)
phi_minus = apply_cnot(phi_minus, 0, 1)

# 3. Psi+ = (|01> + |10>) / sqrt(2)
psi_plus = create_state(2)
psi_plus = apply_gate(psi_plus, "X", 1)
psi_plus = apply_gate(psi_plus, "H", 0)
psi_plus = apply_cnot(psi_plus, 0, 1)

# 4. Psi- = (|01> - |10>) / sqrt(2)
psi_minus = create_state(2)
psi_minus = apply_gate(psi_minus, "X", 0)
psi_minus = apply_gate(psi_minus, "X", 1)
psi_minus = apply_gate(psi_minus, "H", 0)
psi_minus = apply_cnot(psi_minus, 0, 1)

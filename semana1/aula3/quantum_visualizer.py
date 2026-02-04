import numpy as np
import plotly.express as px

from semana1.aula3.quantumstate import QuantumState

class QuantumVisualizer:
    """responsavel pela visualizacao dos estados"""

    @staticmethod
    def plot_state(state: QuantumState, title: str = "Estado Quantico"):
        vector = state.vector
        amplitudes = np.abs(vector)
        phases = np.angle(vector)

        labels = [f"|{i:0{state.n_qubits}b}>" for i in range(len(vector))]

        fig = px.bar(
            x = labels,
            y = amplitudes,
            color = phases,
            labels = {'x': 'Base Computacional', 
                      'y': 'Amplitude',
                      'color': 'Fase (rad)'},
            title = title,
            color_continuous_scale='Viridis'
        )
        fig.show()


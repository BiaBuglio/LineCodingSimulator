import numpy as np

def analyze_signal(signal, time, bit_rate):
    """
    Analisa o sinal codificado para transições, componente DC e largura de banda relativa.

    Parâmetros:
    signal (np.array): O sinal codificado
    time (np.array): Array de tempo
    bit_rate (float): Taxa de bits em bits por segundo

    Retorna:
    dict: Resultados da análise
    """
    # Transitions: Number of times the signal changes level (from one value to another)
    diff = np.diff(signal)
    transitions = np.sum(diff != 0)

    # DC Component: Average value of the signal
    dc_component = np.mean(signal)

    # Relative Bandwidth: Estimated based on number of transitions
    # Simple estimate: bandwidth proportional to transitions per second
    total_time = time[-1] - time[0]
    transitions_per_second = transitions / total_time
    relative_bandwidth = transitions_per_second / bit_rate

    return {
        'transitions': transitions,
        'dc_component': dc_component,
        'relative_bandwidth': relative_bandwidth
    }

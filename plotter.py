import matplotlib.pyplot as plt

def plot_signal(signal, time, scheme, bit_rate=1.0):
    """
    Plota o sinal codificado ao longo do tempo usando gráfico de degrau.

    Parâmetros:
    signal (np.array): O sinal codificado
    time (np.array): Array de tempo
    scheme (str): Nome do esquema de codificação para o título
    bit_rate (float): Taxa de bits em bits por segundo
    """
    plt.figure(figsize=(10, 6))
    plt.step(time, signal, where='post', linewidth=2)
    plt.title(f'Line Coding: {scheme}')
    plt.xlabel('Time (s)')
    plt.ylabel('Amplitude')
    plt.grid(True)
    plt.ylim(-1.5, 1.5)
    # Indicate bit boundaries
    num_bits = len(signal) // 100  # samples_per_bit = 100
    bit_duration = 1.0 / bit_rate  # Bit duration in seconds
    for i in range(1, num_bits):
        plt.axvline(x=i * bit_duration, color='red', linestyle='--', alpha=0.5)
    plt.show()

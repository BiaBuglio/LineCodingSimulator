import numpy as np

def encode_signal(data, scheme, bit_rate):
    """
    Codifica dados binários em um sinal codificado em linha.

    Parâmetros:
    data (str): String binária (ex.: '101010')
    scheme (str): Esquema de codificação ('NRZ-L', 'NRZ-I', 'RZ', 'Manchester', 'Differential Manchester', 'AMI', 'Pseudoternary')
    bit_rate (float): Taxa de bits em bits por segundo

    Retorna:
    tuple: (array do sinal, array de tempo)
    """
    bits = np.array([int(b) for b in data])
    num_bits = len(bits)
    samples_per_bit = 100  # High resolution for smooth plots
    total_samples = num_bits * samples_per_bit
    time = np.linspace(0, num_bits / bit_rate, total_samples)
    signal = np.zeros(total_samples)

    if scheme == 'NRZ-L':
        for i, bit in enumerate(bits):
            start = i * samples_per_bit
            end = (i + 1) * samples_per_bit
            signal[start:end] = 1 if bit else -1
    elif scheme == 'NRZ-I':
        current_level = -1  # Start with low
        for i, bit in enumerate(bits):
            start = i * samples_per_bit
            end = (i + 1) * samples_per_bit
            if bit:
                current_level = -current_level
            signal[start:end] = current_level
    elif scheme == 'RZ':
        for i, bit in enumerate(bits):
            start = i * samples_per_bit
            mid = start + samples_per_bit // 2
            end = (i + 1) * samples_per_bit
            if bit:
                signal[start:mid] = 1
                signal[mid:end] = 0
            else:
                signal[start:end] = 0
    elif scheme == 'Manchester':
        for i, bit in enumerate(bits):
            start = i * samples_per_bit
            mid = start + samples_per_bit // 2
            end = (i + 1) * samples_per_bit
            if bit:
                signal[start:mid] = -1
                signal[mid:end] = 1
            else:
                signal[start:mid] = 1
                signal[mid:end] = -1
    elif scheme == 'Differential Manchester':
        last_transition = False  # Track if there was a transition at start
        for i, bit in enumerate(bits):
            start = i * samples_per_bit
            mid = start + samples_per_bit // 2
            end = (i + 1) * samples_per_bit
            if bit:
                # No transition at start, but always transition at mid
                signal[start:mid] = 1 if not last_transition else -1
                signal[mid:end] = -signal[start]
                last_transition = False
            else:
                # Transition at start, transition at mid
                signal[start:mid] = -1 if last_transition else 1
                signal[mid:end] = -signal[start]
                last_transition = True
    elif scheme == 'AMI':
        last_polarity = 1
        for i, bit in enumerate(bits):
            start = i * samples_per_bit
            end = (i + 1) * samples_per_bit
            if bit:
                signal[start:end] = last_polarity
                last_polarity = -last_polarity
            else:
                signal[start:end] = 0
    elif scheme == 'Pseudoternary':
        last_polarity = 1
        for i, bit in enumerate(bits):
            start = i * samples_per_bit
            end = (i + 1) * samples_per_bit
            if bit:
                signal[start:end] = 0
            else:
                signal[start:end] = last_polarity
                last_polarity = -last_polarity

    return signal, time

import argparse
import sys
import numpy as np
from line_coding import encode_signal
from analyzer import analyze_signal
from plotter import plot_signal

def main():
    if len(sys.argv) == 1:
        # Sem argumentos, iniciar GUI
        from gui import LineCodingGUI
        app = LineCodingGUI()
        app.mainloop()
    else:
        # Modo CLI
        parser = argparse.ArgumentParser(description='Simulador de Codificação de Linha')
        parser.add_argument('--data', type=str, default='101010', help='String de dados binários para codificar')
        parser.add_argument('--scheme', type=str, default='NRZ-L', choices=['NRZ-L', 'NRZ-I', 'RZ', 'Manchester', 'Manchester Diferencial', 'AMI', 'Pseudoternário'], help='Esquema de codificação de linha')
        parser.add_argument('--bit_rate', type=float, default=1.0, help='Taxa de bits em bits por segundo')
        parser.add_argument('--file', type=str, help='Caminho para arquivo .txt contendo dados binários')
        args = parser.parse_args()

        # Ler dados do arquivo se fornecido
        if args.file:
            with open(args.file, 'r') as f:
                data = f.read().strip()
        else:
            data = args.data

        # Codificar o sinal
        signal, time = encode_signal(data, args.scheme, args.bit_rate)

        # Analisar o sinal
        analysis = analyze_signal(signal, time, args.bit_rate)

        # Imprimir análise
        print("Análise do Sinal:")
        print(f"Transições: {analysis['transitions']}")
        print(f"Componente DC: {analysis['dc_component']:.3f}")
        print(f"Largura de Banda Relativa: {analysis['relative_bandwidth']:.3f}")

        # Plotar o sinal
        plot_signal(signal, time, args.scheme, args.bit_rate)

if __name__ == '__main__':
    main()

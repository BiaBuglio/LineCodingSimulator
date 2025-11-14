import tkinter as tk
from tkinter import ttk, filedialog
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class LineCodingGUI(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Simulador de Codificação de Linha")
        self.configure(bg='#2b2b2b')  # fundo cinza escuro

        # Fontes
        self.font = ('Comic Sans MS', 10)
        self.title_font = ('Comic Sans MS', 14, 'bold')

        # Widgets
        tk.Label(self, text="Simulador de Codificação de Linha", font=self.title_font, bg='#2b2b2b', fg='white').pack(pady=10)

        # Linha de Dados Binários
        frame1 = tk.Frame(self, bg='#2b2b2b')
        tk.Label(frame1, text="Dados Binários:", font=self.font, bg='#2b2b2b', fg='white').pack(side=tk.LEFT)
        self.data_entry = tk.Entry(frame1, font=self.font)
        self.data_entry.pack(side=tk.LEFT)
        frame1.pack(pady=5)

        # Botão de entrada de arquivo abaixo dos dados binários
        frame2 = tk.Frame(self, bg='#2b2b2b')
        self.file_button = tk.Button(frame2, text="Carregar de arquivo .txt", command=self.load_file, bg='#ff0000', fg='white', font=self.font)
        self.file_button.pack(side=tk.LEFT)
        frame2.pack(pady=5)

        # Linha de Esquema
        frame3 = tk.Frame(self, bg='#2b2b2b')
        tk.Label(frame3, text="Esquema:", font=self.font, bg='#2b2b2b', fg='white').pack(side=tk.LEFT)
        self.scheme_var = tk.StringVar(value='NRZ-L')
        self.scheme_combo = ttk.Combobox(frame3, textvariable=self.scheme_var, values=['NRZ-L', 'NRZ-I', 'RZ', 'Manchester', 'Manchester Diferencial', 'AMI', 'Pseudoternário'], font=self.font)
        self.scheme_combo.pack(side=tk.LEFT)
        frame3.pack(pady=5)

        # Linha de Taxa de Bits
        frame4 = tk.Frame(self, bg='#2b2b2b')
        tk.Label(frame4, text="Taxa de Bits:", font=self.font, bg='#2b2b2b', fg='white').pack(side=tk.LEFT)
        self.bit_rate_entry = tk.Entry(frame4, font=self.font)
        self.bit_rate_entry.pack(side=tk.LEFT)
        frame4.pack(pady=5)

        # Botão Executar centralizado
        frame5 = tk.Frame(self, bg='#2b2b2b')
        self.run_button = tk.Button(frame5, text="Executar Simulação", command=self.run_simulation, bg='#ff0000', fg='white', font=self.font)
        self.run_button.pack(anchor='center')
        frame5.pack(pady=10)

        self.analysis_text = tk.Text(self, height=5, font=self.font, bg='#2b2b2b', fg='white', insertbackground='white')
        self.analysis_text.pack(pady=10)

        # Botão de Download
        self.download_button = tk.Button(self, text="Baixar Gráfico como PNG", command=self.download_plot, bg='#ff0000', fg='white', font=self.font)
        self.download_button.pack(pady=10)

        # Canvas do gráfico
        self.fig = Figure(figsize=(8,4), facecolor='#2b2b2b')
        self.ax = self.fig.add_subplot(111)
        self.ax.set_facecolor('#2b2b2b')
        self.ax.tick_params(colors='white')
        self.ax.xaxis.label.set_color('white')
        self.ax.yaxis.label.set_color('white')
        self.ax.title.set_color('white')
        self.canvas = FigureCanvasTkAgg(self.fig, master=self)
        self.canvas.get_tk_widget().pack()

    def run_simulation(self):
        data = self.data_entry.get()
        scheme = self.scheme_var.get()
        try:
            bit_rate = float(self.bit_rate_entry.get())
        except ValueError:
            self.analysis_text.delete(1.0, tk.END)
            self.analysis_text.insert(tk.END, "Taxa de bits inválida. Por favor, insira um número.")
            return

        # Importar funções
        from line_coding import encode_signal
        from analyzer import analyze_signal

        # Codificar
        signal, time = encode_signal(data, scheme, bit_rate)

        # Analisar
        analysis = analyze_signal(signal, time, bit_rate)

        # Exibir análise
        self.analysis_text.delete(1.0, tk.END)
        self.analysis_text.insert(tk.END, f"Análise do Sinal:\nTransições: {analysis['transitions']}\nComponente DC: {analysis['dc_component']:.3f}\nLargura de Banda Relativa: {analysis['relative_bandwidth']:.3f}")

        # Plotar
        self.ax.clear()
        self.ax.step(time, signal, where='post', linewidth=2, color='red')
        self.ax.set_title(f'Codificação de Linha: {scheme}', color='white')
        self.ax.set_xlabel('Tempo (s)', color='white')
        self.ax.set_ylabel('Amplitude', color='white')
        self.ax.grid(True, color='gray')
        self.ax.set_ylim(-1.5, 1.5)
        # Indicar limites de bits
        num_bits = len(signal) // 100  # samples_per_bit = 100
        bit_duration = 1.0 / bit_rate  # Duração do bit em segundos
        for i in range(1, num_bits):
            self.ax.axvline(x=i * bit_duration, color='red', linestyle='--', alpha=0.5)
        self.canvas.draw()

    def load_file(self):
        file_path = filedialog.askopenfilename(filetypes=[("Arquivos de texto", "*.txt")])
        if file_path:
            with open(file_path, 'r') as f:
                data = f.read().strip()
            self.data_entry.delete(0, tk.END)
            self.data_entry.insert(0, data)

    def download_plot(self):
        file_path = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("Arquivos PNG", "*.png")])
        if file_path:
            self.fig.savefig(file_path, facecolor='#2b2b2b')

if __name__ == '__main__':
    app = LineCodingGUI()
    app.mainloop()

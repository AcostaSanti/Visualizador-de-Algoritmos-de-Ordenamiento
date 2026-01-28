import tkinter as tk
import random
from algorithms import bubble_sort, quick_sort, selection_sort

WIDTH = 800
HEIGHT = 400
BAR_WIDTH = 20


class AlgorithmVisualizer:
    def __init__(self, root):
        self.root = root
        self.root.title("Visualizador de Algoritmos")

        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="white")
        self.canvas.pack(pady=10)

        self.data = []
        self.comparisons = 0

        self.paused = False
        self.running = False

        controls = tk.Frame(root)
        controls.pack()

        tk.Button(controls, text="Generar lista", command=self.generate_data)\
            .pack(side=tk.LEFT, padx=5)

        self.bubble_btn = tk.Button(controls, text="Bubble Sort", command=self.start_bubble)
        
        self.bubble_btn.pack(side=tk.LEFT, padx=5)

        self.selection_btn = tk.Button(controls, text="Selection Sort", command=self.start_selection)
        self.selection_btn.pack(side=tk.LEFT, padx=5)

        self.quick_btn = tk.Button(controls, text="Quick Sort", command=self.start_quick)
        self.quick_btn.pack(side=tk.LEFT, padx=5)
        
        self.pause_btn = tk.Button(
            controls,
            text="Pausar",
            command=self.toggle_pause
        )
        self.pause_btn.pack(side=tk.LEFT, padx=5)

        self.speed = tk.IntVar(value=100)
        tk.Label(controls, text="Velocidad").pack(side=tk.LEFT, padx=5)

        tk.Scale(
            controls,
            from_=10,
            to=500,
            orient=tk.HORIZONTAL,
            variable=self.speed
        ).pack(side=tk.LEFT)

        self.reset_btn = tk.Button(
            controls,
            text = "Reiniciar",
            command = self.reset
        )
        self.reset_btn.pack(side=tk.LEFT, padx=5)

        self.algo_buttons = [
            self.bubble_btn,
            self.selection_btn,
            self.quick_btn
        ]

        self.info_label = tk.Label(
            root,
            text="Comparaciones: 0 | Complejidad:"
        )
        self.info_label.pack(pady=5)

    # -------- DATA --------

    def generate_data(self):
        self.data = [random.randint(10, HEIGHT) for _ in range(30)]
        self.draw_data()

    # -------- SORTS --------

    def start_bubble(self):
        if self.running:
            return
        self.running = True
        self.disable_algo_buttons()

        self.generator = bubble_sort(self.data)

        self.comparisons = 0
        self.current_complexity = "O(n²)"
        self.animate(self.current_complexity)

    def start_selection(self):
        if self.running:
            return
        self.running = True
        self.disable_algo_buttons()

        self.comparisons = 0
        self.generator = selection_sort(self.data)
        self.animate("O(n²)")

    def start_quick(self):
        if self.running:
            return
        self.running = True
        self.disable_algo_buttons()

        self.comparisons = 0
        self.generator = quick_sort(self.data, 0, len(self.data) - 1)
        self.animate("O(n log n)")
    
    def toggle_pause(self):
        self.paused = not self.paused
        self.pause_btn.config(
            text="Continuar" if self.paused else "Pausar"
        )
        if not self.paused:
            self.animate(self.current_complexity)

    def reset(self):
        self.paused = False
        self.running = False
        self.generator = None
        self.comparisons = 0

        self.enable_algo_buttons()
        self.pause_btn.config(text="Pausar")   

        self.draw_data()
        self.info_label.config(text="Comparaciones: 0 | Complejidad: -")
    
    def disable_algo_buttons(self):
        for btn in self.algo_buttons:
            btn.config(state=tk.DISABLED)

    def enable_algo_buttons(self):
        for btn in self.algo_buttons:
            btn.config(state=tk.NORMAL)


    # -------- ANIMATION --------

    def animate(self, complexity):
        if self.generator is None:
            return

        if self.paused:
            self.root.after(100, lambda: self.animate(complexity))
            return

        try:
            data, colors = next(self.generator)
            self.data = data
            self.draw_data(colors)

            self.comparisons += 1
            self.info_label.config(
                text=f"Comparaciones: {self.comparisons} | Complejidad: {complexity}"
            )

            self.root.after(self.speed.get(), lambda: self.animate(complexity))

        except StopIteration:
            self.generator = None
            self.running = False
            self.enable_algo_buttons()


    # -------- DRAW --------

    def draw_data(self, colors=None):
        self.canvas.delete("all")
        if colors is None:
            colors = ["skyblue"] * len(self.data)

        for i, value in enumerate(self.data):
            x0 = i * BAR_WIDTH
            y0 = HEIGHT - value
            x1 = x0 + BAR_WIDTH - 2
            y1 = HEIGHT

            self.canvas.create_rectangle(
                x0, y0, x1, y1,
                fill=colors[i]
            )

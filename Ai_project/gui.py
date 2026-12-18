# gui.py
# الملف ده مسؤول عن الواجهة (Tkinter): رسم المتاهة والأزرار وجدول المقارنة

import tkinter as tk
from tkinter import ttk, messagebox
from maze import Maze
from algorithms import bfs, dfs, astar

CELL = 35  # حجم الخلية الواحدة بالبكسل

# الألوان
COLOR_EMPTY = "white"
COLOR_WALL = "black"
COLOR_START = "green"
COLOR_GOAL = "red"
COLOR_VISITED = "#9ecbff"  # أزرق فاتح: الخلايا اللي الخوارزمية زارتها
COLOR_PATH = "gold"        # أصفر: الطريق النهائي

# أسماء الخوارزميات والدوال بتاعتها
ALGORITHMS = {"BFS": bfs, "DFS": dfs, "A*": astar}


class MazeGUI:
    def __init__(self, root):
        self.root = root
        root.title("Maze Solver - BFS / DFS / A*")
        self.maze = Maze(15, 15)
        self.last_cell = None  # آخر خلية دوسنا عليها (عشان السحب بالماوس)

        # اللوحة اللي بنرسم عليها الشبكة
        self.canvas = tk.Canvas(
            root,
            width=self.maze.cols * CELL,
            height=self.maze.rows * CELL,
            bg="white",
        )
        self.canvas.pack(padx=10, pady=10)
        self.canvas.bind("<Button-1>", self.on_click)
        self.canvas.bind("<B1-Motion>", self.on_drag)

        # صف الأزرار
        controls = tk.Frame(root)
        controls.pack(pady=5)

        self.algo_var = tk.StringVar(value="BFS")
        ttk.Combobox(
            controls,
            textvariable=self.algo_var,
            values=list(ALGORITHMS.keys()),
            state="readonly",
            width=6,
        ).grid(row=0, column=0, padx=5)

        ttk.Button(controls, text="Solve", command=self.solve).grid(row=0, column=1, padx=5)
        ttk.Button(controls, text="Compare All", command=self.compare_all).grid(row=0, column=2, padx=5)
        ttk.Button(controls, text="Random Maze", command=self.random_maze).grid(row=0, column=3, padx=5)
        ttk.Button(controls, text="Clear", command=self.clear).grid(row=0, column=4, padx=5)

        # رسالة الحالة
        self.status = tk.Label(root, text="دوس على الخلايا عشان ترسم حيطان", font=("Arial", 12))
        self.status.pack(pady=5)

        # جدول المقارنة
        columns = ("algo", "length", "visited", "time")
        self.table = ttk.Treeview(root, columns=columns, show="headings", height=3)
        self.table.heading("algo", text="Algorithm")
        self.table.heading("length", text="Path Length")
        self.table.heading("visited", text="Visited Cells")
        self.table.heading("time", text="Time (ms)")
        for col in columns:
            self.table.column(col, width=120, anchor="center")
        self.table.pack(padx=10, pady=10)

        self.draw()

    # ---------- الرسم ----------
    def draw(self, visited=None, path=None):
        # بنمسح اللوحة وبنرسم كل الخلايا من الأول
        self.canvas.delete("all")
        visited = set(visited) if visited else set()
        path = set(path) if path else set()

        for r in range(self.maze.rows):
            for c in range(self.maze.cols):
                cell = (r, c)
                # بنختار اللون حسب نوع الخلية
                if cell == self.maze.start:
                    color = COLOR_START
                elif cell == self.maze.goal:
                    color = COLOR_GOAL
                elif self.maze.is_wall(cell):
                    color = COLOR_WALL
                elif cell in path:
                    color = COLOR_PATH
                elif cell in visited:
                    color = COLOR_VISITED
                else:
                    color = COLOR_EMPTY

                x1, y1 = c * CELL, r * CELL
                self.canvas.create_rectangle(
                    x1, y1, x1 + CELL, y1 + CELL, fill=color, outline="gray"
                )

    # ---------- الماوس ----------
    def get_cell(self, event):
        # بنحوّل مكان الماوس (x, y) لرقم الصف والعمود
        r, c = event.y // CELL, event.x // CELL
        if 0 <= r < self.maze.rows and 0 <= c < self.maze.cols:
            return (r, c)
        return None

    def on_click(self, event):
        cell = self.get_cell(event)
        if cell is None:
            return
        self.last_cell = cell
        # validation: ممنوع حيطة على البداية أو النهاية
        if not self.maze.toggle_wall(cell):
            messagebox.showwarning("حركة غلط", "مينفعش تحط حيطة على نقطة البداية أو النهاية")
            return
        self.draw()

    def on_drag(self, event):
        cell = self.get_cell(event)
        # لو لسه في نفس الخلية أو برا الشبكة ما نعملش حاجة
        if cell is None or cell == self.last_cell:
            return
        self.last_cell = cell
        self.maze.toggle_wall(cell)
        self.draw()

    # ---------- الأزرار ----------
    def solve(self):
        # بنشغّل الخوارزمية اللي اختارها المستخدم
        name = self.algo_var.get()
        path, visited, ms = ALGORITHMS[name](self.maze)

        if path is None:
            # validation: مفيش طريق
            self.draw(visited=visited)
            self.status.config(text=f"{name}: مفيش طريق!")
            messagebox.showinfo("مفيش حل", "مفيش طريق بين البداية والنهاية")
            return

        self.draw(visited=visited, path=path)
        self.status.config(
            text=f"{name}: طول الطريق = {len(path) - 1} | الخلايا المزورة = {len(visited)} | {ms:.3f} ms"
        )

    def compare_all(self):
        # بنشغّل الـ 3 خوارزميات ونملا الجدول
        for row in self.table.get_children():
            self.table.delete(row)

        for name, func in ALGORITHMS.items():
            path, visited, ms = func(self.maze)
            length = len(path) - 1 if path else "No path"
            self.table.insert("", "end", values=(name, length, len(visited), f"{ms:.3f}"))

        self.status.config(text="تمت المقارنة بين الـ 3 خوارزميات")

    def random_maze(self):
        self.maze.random_maze()
        self.draw()
        self.status.config(text="اتعملت متاهة عشوائية")

    def clear(self):
        self.maze.clear()
        self.draw()
        self.status.config(text="اتمسحت كل الحيطان")
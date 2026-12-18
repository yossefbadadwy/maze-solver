# main.py
# ده الملف اللي بنشغّل منه البرنامج

import tkinter as tk
from gui import MazeGUI

if __name__ == "__main__":
    root = tk.Tk()
    app = MazeGUI(root)
    root.mainloop()
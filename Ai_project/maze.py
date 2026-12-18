# maze.py
# الملف ده مسؤول عن تمثيل المتاهة (الشبكة) والحيطان والجيران

class Maze:
    def __init__(self, rows=15, cols=15):
        # عدد الصفوف والأعمدة
        self.rows = rows
        self.cols = cols
        # الشبكة: list of lists
        # 0 = خلية فاضية (ينفع نمشي فيها)، 1 = حيطة
        self.grid = [[0 for _ in range(cols)] for _ in range(rows)]
        # نقطة البداية (صف، عمود) في أعلى الشمال
        self.start = (0, 0)
        # نقطة النهاية (صف، عمود) في أسفل اليمين
        self.goal = (rows - 1, cols - 1)

    def is_wall(self, cell):
        # بترجّع True لو الخلية دي حيطة
        r, c = cell
        return self.grid[r][c] == 1

    def toggle_wall(self, cell):
        # بتقلب الخلية: لو حيطة تبقى فاضية، ولو فاضية تبقى حيطة
        # ممنوع نحط حيطة على البداية أو النهاية
        if cell == self.start or cell == self.goal:
            return False
        r, c = cell
        self.grid[r][c] = 1 - self.grid[r][c]
        return True

    def get_neighbors(self, cell):
        # بترجّع الخلايا المجاورة اللي ينفع نروحلها (فوق، تحت، شمال، يمين)
        r, c = cell
        neighbors = []
        # الاتجاهات الأربعة: فوق، تحت، شمال، يمين
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            # نتأكد إن الخلية جوه حدود الشبكة وإنها مش حيطة
            if 0 <= nr < self.rows and 0 <= nc < self.cols:
                if self.grid[nr][nc] == 0:
                    neighbors.append((nr, nc))
        return neighbors

    def clear(self):
        # بتمسح كل الحيطان
        self.grid = [[0 for _ in range(self.cols)] for _ in range(self.rows)]

    def random_maze(self, density=0.25):
        # بتعمل متاهة عشوائية: كل خلية ليها احتمال تبقى حيطة
        import random
        self.clear()
        for r in range(self.rows):
            for c in range(self.cols):
                if (r, c) != self.start and (r, c) != self.goal:
                    if random.random() < density:
                        self.grid[r][c] = 1
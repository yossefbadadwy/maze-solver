# algorithms.py
# الملف ده فيه الـ 3 خوارزميات: BFS و DFS و A*
# كل دالة بترجّع 3 حاجات: الطريق، الخلايا اللي زارتها، والزمن بالـ ms

import time
import heapq  # مكتبة جاهزة للـ Priority Queue
from collections import deque  # للـ Queue بتاعة BFS


def build_path(parent, goal):
    # بنرجع من النهاية للبداية باستخدام parent عشان نبني الطريق
    path = []
    cell = goal
    while cell is not None:
        path.append(cell)
        cell = parent[cell]
    path.reverse()  # نعكسه عشان يبقى من البداية للنهاية
    return path


def bfs(maze):
    # BFS: بتستخدم Queue (الأول يدخل الأول يخرج)
    # بتضمن أقصر طريق بعدد الخطوات
    start_time = time.time()
    queue = deque([maze.start])
    parent = {maze.start: None}  # بنحفظ كل خلية جت منين
    visited_order = []  # ترتيب الخلايا اللي زرناها

    while queue:
        current = queue.popleft()  # ناخد من أول الطابور
        visited_order.append(current)

        if current == maze.goal:
            ms = (time.time() - start_time) * 1000
            return build_path(parent, current), visited_order, ms

        for nb in maze.get_neighbors(current):
            if nb not in parent:  # لو لسه ما زرناهاش
                parent[nb] = current
                queue.append(nb)  # نضيفها في آخر الطابور

    ms = (time.time() - start_time) * 1000
    return None, visited_order, ms  # مفيش طريق


def dfs(maze):
    # DFS: بتستخدم Stack (الأخير يدخل الأول يخرج)
    # بتنزل في طريق لحد آخره، وممكن تدي طريق طويل
    start_time = time.time()
    stack = [maze.start]
    parent = {maze.start: None}
    visited_order = []
    visited = set()

    while stack:
        current = stack.pop()  # ناخد من آخر الـ stack
        if current in visited:
            continue
        visited.add(current)
        visited_order.append(current)

        if current == maze.goal:
            ms = (time.time() - start_time) * 1000
            return build_path(parent, current), visited_order, ms

        for nb in maze.get_neighbors(current):
            if nb not in visited:
                parent[nb] = current
                stack.append(nb)

    ms = (time.time() - start_time) * 1000
    return None, visited_order, ms


def heuristic(a, b):
    # Manhattan distance: المسافة بالصفوف + المسافة بالأعمدة
    # بتقدّر قد إيه الخلية قريبة من النهاية
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def astar(maze):
    # A*: بتستخدم Priority Queue
    # f = g + h
    # g = الخطوات اللي مشيناها من البداية
    # h = تقدير المسافة المتبقية للنهاية
    start_time = time.time()
    heap = [(heuristic(maze.start, maze.goal), 0, maze.start)]
    parent = {maze.start: None}
    g_cost = {maze.start: 0}
    visited_order = []
    closed = set()

    while heap:
        f, neg_g, current = heapq.heappop(heap)  # بتطلّع الخلية اللي أقل f
        g = -neg_g  # بنرجّع g لقيمتها الموجبة
        if current in closed:
            continue
        closed.add(current)
        visited_order.append(current)

        if current == maze.goal:
            ms = (time.time() - start_time) * 1000
            return build_path(parent, current), visited_order, ms

        for nb in maze.get_neighbors(current):
            new_g = g + 1  # كل خطوة تكلفتها 1
            if nb not in g_cost or new_g < g_cost[nb]:
                g_cost[nb] = new_g
                parent[nb] = current
                f_new = new_g + heuristic(nb, maze.goal)
                heapq.heappush(heap, (f_new, -new_g, nb))

    ms = (time.time() - start_time) * 1000
    return None, visited_order, ms
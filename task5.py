import uuid
import networkx as nx
import matplotlib.pyplot as plt
import collections

class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())

def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer
            pos[node.left.id] = (l, y - 1)
            l = add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            r = add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph

def draw_tree(tree_root, title="Tree Visualization"):
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}

    plt.figure(figsize=(8, 5))
    plt.title(title)
    nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors)
    plt.show()


def generate_color_gradient(start_hex, end_hex, steps):
    # Конвертуємо Hex у RGB
    def hex_to_rgb(hex_color):
        hex_color = hex_color.lstrip('#')
        return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

    def rgb_to_hex(rgb_color):
        return '#{:02x}{:02x}{:02x}'.format(*rgb_color)

    start_rgb = hex_to_rgb(start_hex)
    end_rgb = hex_to_rgb(end_hex)

    colors = []
    for i in range(steps):
        t = i / (steps - 1) if steps > 1 else 0
        interpolated_rgb = (
            int(start_rgb[0] + (end_rgb[0] - start_rgb[0]) * t),
            int(start_rgb[1] + (end_rgb[1] - start_rgb[1]) * t),
            int(start_rgb[2] + (end_rgb[2] - start_rgb[2]) * t),
        )
        colors.append(rgb_to_hex(interpolated_rgb))

    return colors


def visualize_traversal(root, traversal_func, title):
    """
    Загальна функція для візуалізації.
    1. Отримує порядок відвідування вузлів від traversal_func.
    2. Генерує градієнт кольорів.
    3. Присвоює кольори вузлам.
    4. Малює дерево.
    """
    visited_order = traversal_func(root)

    # #1296F0 - яскравий синій (початок)
    # #CCEEFF - дуже світлий блакитний (кінець)
    colors = generate_color_gradient("#1296F0", "#FFFFE0", len(visited_order))

    for i, node in enumerate(visited_order):
        node.color = colors[i]

    draw_tree(root, title=f"{title} (Dark -> Light indicates order)")

def dfs_iterative(root):
    visited = []
    stack = [root]

    while stack:
        node = stack.pop()
        if node:
            visited.append(node)
            # Додаємо правий, потім лівий, щоб лівий оброблявся першим (LIFO)
            if node.right:
                stack.append(node.right)
            if node.left:
                stack.append(node.left)
    return visited

def bfs_iterative(root):
    visited = []
    queue = collections.deque([root])

    while queue:
        node = queue.popleft()
        if node:
            visited.append(node)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
    return visited


root = Node(0)
root.left = Node(4)
root.left.left = Node(5)
root.left.right = Node(10)
root.right = Node(1)
root.right.left = Node(3)

visualize_traversal(root, dfs_iterative, "DFS Visualization (Depth First)")

def reset_colors(node):
    if node:
        node.color = "skyblue"
        reset_colors(node.left)
        reset_colors(node.right)
reset_colors(root)

visualize_traversal(root, bfs_iterative, "BFS Visualization (Breadth First)")
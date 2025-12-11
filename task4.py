import uuid
import networkx as nx
import matplotlib.pyplot as plt
import heapq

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

def draw_tree(tree_root):
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}

    plt.figure(figsize=(8, 5))
    nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors)
    plt.show()


def draw_heap(heap_list):
    """
    Перетворює масив (купу) у дерево вузлів Node і візуалізує його.
    """
    if not heap_list:
        return

    nodes = []
    for i, val in enumerate(heap_list):
        color = "skyblue" if i != 0 else "cornflowerblue" # Корінь виділимо кольором
        nodes.append(Node(val, color))

    # Встановлення зв'язків
    for i, node in enumerate(nodes):
        left_index = 2 * i + 1
        right_index = 2 * i + 2

        # Якщо існує лівий нащадок
        if left_index < len(nodes):
            node.left = nodes[left_index]

        # Якщо існує правий нащадок
        if right_index < len(nodes):
            node.right = nodes[right_index]

    # 3. Візуалізація дерева, починаючи з кореня (індекс 0)
    draw_tree(nodes[0])


data = [10, 4, 5, 30, 3, 1, 20]

heapq.heapify(data)
print("Min-Heap array:", data)

draw_heap(data)
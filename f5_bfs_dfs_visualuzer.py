from collections import deque
import uuid
import matplotlib.pyplot as plt
import networkx as nx


class Node:

    def __init__(self, key, color = "#1296F0"):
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
            l = x - 1 / 2**layer
            pos[node.left.id] = (l, y - 1)
            add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)

        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2**layer
            pos[node.right.id] = (r, y - 1)
            add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)

    return graph


def draw_tree(tree_root, title="Binary Tree"):
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]["color"] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]["label"] for node in tree.nodes(data=True)}

    plt.figure(figsize=(8, 5))
    plt.title(title)
    nx.draw(
        tree,
        pos=pos,
        labels=labels,
        arrows=False,
        node_size=2500,
        node_color=colors,
    )
    plt.show()


def generate_colors(steps):
    colors = []
    if steps == 0:
        return colors
    if steps == 1:
        return ["#103060"]

    for i in range(steps):
        factor = i / (steps - 1)

        r = int(16 + (180 - 16) * factor)
        g = int(32 + (220 - 32) * factor)
        b = int(64 + (255 - 64) * factor)

        hex_color = f"#{r:02X}{g:02X}{b:02X}"
        colors.append(hex_color)

    return colors


def visualize_dfs(root, total_nodes):
    if not root:
        return

    colors = generate_colors(total_nodes)
    color_index = 0

    stack = [root]
    visited = set()

    while stack:
        node = stack.pop()

        if node.id not in visited:
            visited.add(node.id)
            node.color = colors[color_index]
            color_index += 1

            if node.right:
                stack.append(node.right)

            if node.left:
                stack.append(node.left)


def visualize_bfs(root, total_nodes):
    if not root:
        return

    colors = generate_colors(total_nodes)
    color_index = 0

    queue = deque([root])
    visited = set()

    while queue:
        node = queue.popleft()

        if node.id not in visited:
            visited.add(node.id)
            node.color = colors[color_index]
            color_index += 1

            if node.left:
                queue.append(node.left)

            if node.right:
                queue.append(node.right)


def create_test_tree():
    root = Node(0)
    root.left = Node(4)
    root.left.left = Node(5)
    root.left.right = Node(10)
    root.right = Node(1)
    root.right.left = Node(3)

    return root, 6


if __name__ == "__main__":

    tree_dfs, num_nodes = create_test_tree()
    visualize_dfs(tree_dfs, num_nodes)
    draw_tree(tree_dfs, title="DFS Traversal Gradient (Depth First)")

    tree_bfs, num_nodes = create_test_tree()
    visualize_bfs(tree_bfs, num_nodes)
    draw_tree(tree_bfs, title="BFS Traversal Gradient (Breadth First)")
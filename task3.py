import heapq


class Graph:
    def __init__(self):
        # Використовуємо словник для зберігання списку суміжності.
        # Формат: {вершина: [(сусід, вага_ребра), ...]}
        self.edges = {}

    def add_edge(self, u, v, weight, bidirectional=True):
        """
        Додає ребро між вершинами u та v з вагою weight.
        bidirectional: якщо True, граф неорієнтований (двосторонній зв'язок).
        """
        if u not in self.edges:
            self.edges[u] = []
        if v not in self.edges:
            self.edges[v] = []

        self.edges[u].append((v, weight))
        if bidirectional:
            self.edges[v].append((u, weight))

    def dijkstra(self, start_node):
        """
        Реалізація алгоритму Дейкстри з використанням бінарної купи.
        Повертає словник найкоротших відстаней від start_node до всіх інших.
        """
        # Всі відстані нескінченні, крім початкової (вона 0).
        distances = {node: float('inf') for node in self.edges}
        distances[start_node] = 0

        priority_queue = [(0, start_node)]

        while priority_queue:
            # Витягуємо вершину з найменшою відстанню
            current_distance, current_node = heapq.heappop(priority_queue)

            # Якщо витягнута відстань більша за вже знайдену коротшу, пропускаємо.
            if current_distance > distances[current_node]:
                continue

            for neighbor, weight in self.edges[current_node]:
                distance = current_distance + weight

                # Якщо знайдено коротший шлях до сусіда
                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    # Додаємо нову відстань у купу
                    heapq.heappush(priority_queue, (distance, neighbor))

        return distances


if __name__ == "__main__":
    g = Graph()

    # A --5--> B
    # A --10-> C
    # B --3--> C
    # B --2--> D
    # C --1--> D

    g.add_edge('A', 'B', 5)
    g.add_edge('A', 'C', 10)
    g.add_edge('B', 'C', 3)
    g.add_edge('B', 'D', 2)
    g.add_edge('C', 'D', 1)

    # Додамо ще віддалену вершину E, зв'язану з D
    g.add_edge('D', 'E', 4)

    start_vertex = 'A'
    print(f"Обчислення найкоротших шляхів від вершини '{start_vertex}':")

    shortest_paths = g.dijkstra(start_vertex)

    for vertex, distance in shortest_paths.items():
        print(f"Відстань від {start_vertex} до {vertex}: {distance}")
import heapq


def min_cost_to_connect_cables(cables):
    if len(cables) <= 1:
        return 0

    heap = cables[:]
    heapq.heapify(heap)
    total_cost = 0

    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)

        cost = a + b
        total_cost += cost

        heapq.heappush(heap, cost)

    return total_cost


def main():
    cables = [8, 4, 6, 12]  # expected 58
    print(min_cost_to_connect_cables(cables))


main()

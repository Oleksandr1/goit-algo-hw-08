"""
Завдання 3. Мінімальні витрати на об'єднання кабелів (мін-купа).

Кабелі об'єднуються по два; вартість об'єднання = сума довжин двох кабелів.
Щоб мінімізувати загальні витрати, на кожному кроці треба з'єднувати два
найкоротші наявні кабелі — для цього використовуємо мін-купу (heapq).
Це жадібний алгоритм, аналогічний побудові коду Гаффмана; складність O(n log n).

Запуск:
    python task_3.py
"""

import heapq


def min_connection_cost(cables: list[int]) -> int:
    """Повертає мінімальну сумарну вартість об'єднання всіх кабелів в один."""
    if len(cables) < 2:
        return 0  # нема чого з'єднувати

    heap = list(cables)
    heapq.heapify(heap)

    total_cost = 0
    while len(heap) > 1:
        first = heapq.heappop(heap)   # найкоротший
        second = heapq.heappop(heap)  # другий найкоротший
        cost = first + second
        total_cost += cost
        heapq.heappush(heap, cost)    # об'єднаний кабель повертаємо в купу

    return total_cost


def main() -> None:
    cables = [8, 4, 6, 12]
    print("Довжини кабелів:", cables)
    print("Мінімальні загальні витрати:", min_connection_cost(cables))  # 58

    cables2 = [1, 2, 3, 4, 5]
    print("\nДовжини кабелів:", cables2)
    print("Мінімальні загальні витрати:", min_connection_cost(cables2))  # 33

    print("\nОдин кабель:", min_connection_cost([10]))   # 0
    print("Порожній список:", min_connection_cost([]))   # 0


if __name__ == "__main__":
    main()

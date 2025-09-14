
import heapq

def min_cost_to_connect_cables(cables):
    # Додаємо довжини кабелів у мін-купу
    heapq.heapify(cables)
    
    total_cost = 0
    i = 1
    # Поки в купі більше одного елемента
    while len(cables) > 1:
        
        # Витягуємо два найменші кабелі
        cable1 = heapq.heappop(cables)
        cable2 = heapq.heappop(cables)
        
        # Обчислюємо витрати на з'єднання
        connection_cost = cable1 + cable2
        total_cost += connection_cost
        
        # Додаємо новий кабель (суму довжин) назад у купу
        heapq.heappush(cables, connection_cost)

        print(f"Step {i}, get: {cable1} + {cable2}, put: {connection_cost}, total-cost: {total_cost}, cables: {cables}")

        i += 1
        
    return total_cost


def main():
    # Маємо 5-ть кабелів  з довжинами 1, 2, 3, 4, 5
    cable_lengths = sorted(range(1, 6), reverse=True)
    print(f"Довжини кабелів: {cable_lengths}")
    min_cost = min_cost_to_connect_cables(cable_lengths)
    print(f"Мінімальні загальні витрати на з'єднання: {min_cost}")
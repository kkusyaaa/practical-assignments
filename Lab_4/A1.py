
import random
import time

n = int(input("Введите количество примеров: "))

correct = 0
total_time = 0

for i in range(n):
    a = random.randint(2, 9)
    b = random.randint(2, 9)

    print(f"\nВопрос {i + 1}/{n}")

    start_time = time.time()

    while True:
        try:
            answer = int(input(f"{a} × {b} = "))
            break
        except ValueError:
            print("Пожалуйста, введите целое число!")

    elapsed = time.time() - start_time
    total_time += elapsed

    if answer == a * b:
        print(f"Верно! (Время: {elapsed:.1f} сек)")
        correct += 1
    else:
        print(f"Неверно! Правильно: {a * b} "
              f"(Время: {elapsed:.1f} сек)")

average = total_time / n
percent = correct / n * 100

print("\n" + "=" * 50)
print("СТАТИСТИКА:")
print("=" * 50)

print(f"Общее время: {total_time:.1f} секунд")
print(f"Среднее время на вопрос: {average:.1f} сек")
print(f"Правильных ответов: {correct}/{n}")
print(f"Процент правильных: {percent:.1f}%")


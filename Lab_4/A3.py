
while True:
    packets = input("Введите последовательность пакетов: ")

    if len(packets) < 5:
        print("Длина строки должна быть не меньше 5!")
    elif not all(char in "01" for char in packets):
        print("Используйте только символы 0 и 1!")
    else:
        break

total = len(packets)
lost = packets.count("0")

current = 0
max_lost = 0

for packet in packets:
    if packet == "0":
        current += 1

        if current > max_lost:
            max_lost = current
    else:
        current = 0

percent = lost / total * 100

if percent <= 1:
    quality = "Отличное качество"
elif percent <= 5:
    quality = "Хорошее качество"
elif percent <= 10:
    quality = "Удовлетворительное качество"
elif percent <= 20:
    quality = "Плохое качество"
else:
    quality = "Критическое состояние сети"

print("\nРЕЗУЛЬТАТЫ АНАЛИЗА:")
print("Общее количество пакетов:", total)
print("Количество потерянных пакетов:", lost)
print("Самая длинная последовательность потерь:", max_lost)
print(f"Процент потерь: {percent:.1f}%")
print("Качество связи:", quality)


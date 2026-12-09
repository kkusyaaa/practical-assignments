
previous = int(input("Введите предыдущее показание: "))
current = int(input("Введите текущее показание: "))

if current >= previous:
    used = current - previous
else:
    used = 10000 - previous + current

if used <= 300:
    cost = 21

elif used <= 600:
    cost = 21 + (used - 300) * 0.06

elif used <= 800:
    cost = 21 + 300 * 0.06 + (used - 600) * 0.04

else:
    cost = (21 + 300 * 0.06 + 200 * 0.04
            + (used - 800) * 0.025)

average = cost / used if used > 0 else 0

print("\nРЕЗУЛЬТАТ:")
print(f"{'Предыдущее':>12} {'Текущее':>10} "
      f"{'Использовано':>14} {'К оплате':>12} "
      f"{'Ср. цена м^3':>14}")

print(f"{previous:>12} {current:>10} "
      f"{used:>14} {cost:>12.2f} "
      f"{average:>14.2f}")


user_name = input("Приветствую, Как тебя зовут? ")
user_age = int(input("Привет " + user_name + ", сколько тебе лет? "))
user_weight = float(input("Твой вес в килограммах (например: 99.1)? "))
user_height = float(input("Сколько у тебя рост в метрах"
    " (например: 1.91)? "))
WATER_PER_KG = 30
litre = 1000
bmi = user_weight / (user_height ** 2)
bmi = round(bmi, 1)
water_ml = user_weight * WATER_PER_KG
water_l = water_ml / litre

print(f"отчет пользователя: {user_name}, ({user_age} г.)")
print(f"твой индекс массы тела: {bmi}")
print(f"Рекомендуемая норма воды: {water_l} л")
print("Расчет окончен. Будьте здоровы!")

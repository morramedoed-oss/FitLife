user_name = input("Приветствую, Как тебя зовут? ")
user_age = int(input("Привет " + user_name + ", сколько тебе лет? "))
user_weight = float(input("Сколько ты весишь в килограммах? "))
user_height = float(input("Сколько у тебя рост в метрах (укажите через точку)? "))
bmi = user_weight / (user_height  ** 2)
bmi = round(bmi, 1)
water_ml = user_weight * 30
water_l = water_ml / 1000

print(f"отчет пользователя: {user_name}, ({user_age} г.)")
print(f"твой индекс массы тела: {bmi}")
print(f"Рекомендуемая норма воды: {water_l} л")
print("Расчет окончен. Будьте здоровы!")

from datetime import date
name = input("Как вас зовут? ")
birth_year = int(input("Год рождения: "))
year = date.today().year
age = year - birth_year
print(f"Привет, {name}! На конец {year} года вам будет: {age}.")
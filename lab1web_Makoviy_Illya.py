import requests
from flask import Flask

app = Flask(__name__)

# 1. Введення даних користувачем з клавіатури 
country_code = input("Введіть ISO-2 код країни (наприклад: ua, us, gb): ")

@app.route("/")
def home():
    # Формування URL для Світового банку
    url = f"http://api.worldbank.org/v2/country/{country_code}?format=json"
    response = requests.get(url)

    data = response.json()
    response_data = []

    # API Світового банку повертає список: [метадані, самі_дані]
    # Перевіряємо, чи є дані у другому елементі списку
    if len(data) > 1 and data[1]:
        results = data[1]

        for result in results:
            name = result.get('name')
            capital = result.get('capitalCity')
            region = result.get('region', {}).get('value')
            income = result.get('incomeLevel', {}).get('value')

            # Зберігаємо оброблені дані у список
            response_data.append({
                'name': name,
                'capital': capital,
                'region': region,
                'income': income
            })

    # Формування рядка для виведення в браузер
    response_str = ''
    if not response_data:
        response_str = "Дані не знайдено або введено некоректний код."
    else:
        for item in response_data:
            response_str += f"Країна: {item['name']}, Столиця: {item['capital']}, Регіон: {item['region']}, Дохід: {item['income']}<br>"

    return response_str

if __name__ == "__main__":
    app.run()
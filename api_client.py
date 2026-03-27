import requests
import json
from datetime import datetime

# Это имитация API кофейни
# В реальности здесь будет iiko API
def get_coffee_sales():
    """
    Получает данные о продажах кофе
    """
    # Это публичный тестовый API (JSONPlaceholder)
    # В реальном проекте здесь был бы запрос к iiko
    response = requests.get('https://jsonplaceholder.typicode.com/posts')
    
    if response.status_code == 200:
        data = response.json()
        # Имитируем данные о продажах
        sales_data = []
        for item in data[:10]:  # берем первые 10
            sales_data.append({
                'date': datetime.now().strftime('%Y-%m-%d'),
                'drink': f"Coffee {item['id']}",
                'quantity': item['id'] % 10 + 1,
                'revenue': (item['id'] % 10 + 1) * 150
            })
        return sales_data
    else:
        print(f"Ошибка API: {response.status_code}")
        return []

def save_to_json(data, filename='sales.json'):
    """
    Сохраняет данные в JSON файл
    """
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"Сохранено {len(data)} записей в {filename}")

if __name__ == '__main__':
    sales = get_coffee_sales()
    save_to_json(sales)
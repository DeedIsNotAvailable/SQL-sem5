import random
import pandas as pd
import numpy as np
from datetime import date, timedelta

def get_dataset(num_records):

    restaurants = ['Burger King', 'McDonalds', 'KFC', 'Subway', 'Starbucks', 
                'Pizza Hut', 'Dominos', 'Teremok', 'Yandex Lavka', 'Dodo Pizza']

    cities = ['Moscow', 'Saint Petersburg', 'Novosibirsk', 'Yekaterinburg', 
            'Kazan', 'Nizhny Novgorod', 'Chelyabinsk', 'Samara', 'Omsk', 'Rostov']

    payment_methods = ['Credit Card', 'Debit Card', 'Apple Pay', 'Google Pay', 
                    'Cash', 'Yandex Money', 'SberPay']

    menu_items = ['Cheeseburger', 'Big Mac', 'Whopper', 'Chicken McNuggets', 
                'French Fries', 'Caesar Salad', 'Margherita Pizza', 'Cappuccino',
                'Latte', 'Chicken Wings', 'Cola', 'Ice Cream', 'Onion Rings']
    
    rubbish = ['###', '___', '---']

    data = []

    for i in range(num_records):
        if random.random() < 0.02:
            order_id = random.choice([random.randint(1000000, 1000000 + i), None])
        else:
            order_id = 1000000 + i
        
        if random.random() < 0.02:
            order_date = random.choice([date(1999, 1, 1) + timedelta(days=random.randint(0, 364)), None])
        else:
            order_date = date(2025, 1, 1) + timedelta(days=random.randint(0, 364))
        
        if random.random() < 0.02:
            restaurant = 'Empty'
        else:
            restaurant = random.choice(restaurants)
        
        if random.random() < 0.02:
            city = None
        else:
            city = random.choice(cities)
        
        if random.random() < 0.03:
            order_amount = round(np.random.normal(100000, 20000), 2)
        else:
            order_amount = round(np.random.normal(800, 300), 2)
            order_amount = max(150.0, min(2500.0, order_amount))
        
        if random.random() < 0.03:
            delivery_time = random.choice([round(np.random.normal(70, 40), 2), None])
        else:
            delivery_time = random.randint(15, 120)
        
        if random.random() < 0.03:
            payment_method = random.choice([random.choice(rubbish), None])
        else:
            payment_method = random.choice(payment_methods)
        
        if random.random() < 0.03:
            menu_item = random.choice([random.choice(menu_items)+'xxx', 'Empty', None])
        else:
            menu_item = random.choice(menu_items)
        
        if random.random() < 0.4:
            rating = None
        else:
            rating = random.randint(1, 5)
        
        if random.random() < 0.01:
            discount = random.choice([200, 'Empty'])
        else:
            discount = random.choice([0, 5, 10, 15, 20, 30, 50])
        
        record = {
            'order_id': order_id,               # дубликаты, пропуски 2%
            'order_date': order_date,           # выбросы, пропсуки 2%
            'restaurant': restaurant,           # аномалии 2%
            'city': city,                       # пропуски 2%
            'order_amount': order_amount,       # выбросы 3%
            'delivery_time': delivery_time,     # неправильный тип, пропуски 3%
            'payment_method': payment_method,   # мусорные значения, пропуски 3%
            'menu_item': menu_item,             # ошибка в написании, аномалии, пропуски 3%
            'rating': rating,                   # пропуски 40%
            'discount': discount                # нвыбросы, аномалии 1%
        }
        
        data.append(record)

    return pd.DataFrame(data)

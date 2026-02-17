import requests
import csv
from datetime import datetime

def get_vk_stats(domain, token):
    url = "https://api.vk.com"
    params = {
        "domain": domain,
        "count": 10,
        "access_token": token,
        "v": "5.131"
    }
    
    response = requests.get(url, params=params).json()
    
    if "error" in response:
        print(f"Ошибка: {response['error']['error_msg']}")
        return

    posts = response['response']['items']
    
    # Сохранение в CSV 
    with open('my_stats.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Дата', 'Просмотры', 'Лайки', 'ER%'])
        
        for post in posts:
            date = datetime.fromtimestamp(post['date']).strftime('%Y-%m-%d')
            views = post.get('views', {}).get('count', 1)
            likes = post.get('likes', {}).get('count', 0)
            reposts = post.get('reposts', {}).get('count', 0)
            comments = post.get('comments', {}).get('count', 0)
            
            # Расчет ER
            er = round(((likes + reposts + comments) / views) * 100, 2)
            
            writer.writerow([date, views, likes, f"{er}%"])
            print(f"Обработан пост за {date}, ER: {er}%")

# Запуск с токеном
MY_TOKEN = 'ваш токен'
get_vk_stats('ваша страничка', MY_TOKEN)

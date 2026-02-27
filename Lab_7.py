import requests
import json


#Задание 1
city_name = input('Enter city name: ')
key = '2f44ab8d94825710392977b37c24d3ac'
response = requests.post(f'https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={key}&units=metric')
result = json.loads(response.text)

weather_weather = result.get('weather')[0]
weather_main = result.get('main')
weather_wind = result.get('wind')

print(f'The weather in {city_name} right now is:')
print(f'1. The weather may be descripted in several words: {weather_weather["description"]}.')
print(f'2. The temperature is {weather_main["temp"]}°C. It feels like {weather_main["feels_like"]}°C.')
print(f'3. The wind speed is {weather_wind["speed"]}m/s.')
print(f'4. The air pressure is {round(weather_main["pressure"] * 0.1)}kPa.')
print(f'5. The air humidity is {weather_main["humidity"]}%.')


#Задание 2
key = '6a8e4147388d4b36b45cb9aa6c634bd8'
response = requests.get(f'https://newsapi.org/v2/top-headlines?q=trump&apiKey={key}')
response = response.json()


for i, article in enumerate(response['articles'][:], start=1):
    source_name = article.get('source', {}).get('name', 'Не указано')
    author = article.get('author', 'Не указан')
    description = article.get('description', 'Нет описания')
    if description is None:
        description = 'Описание отсутствует'
    url = article.get('url', 'Нет ссылки')
    published_at = article.get('publishedAt', 'Нет даты')

    print(f"Статья №{i}")
    print(f"  Издательство: {source_name}")
    print(f"  Автор: {author}")
    print(f"  Описание: {description}")
    print(f"  Ссылка: {url}")
    print(f"  Дата и время публикации: {published_at}")
    print('\n')
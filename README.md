# Currency Converter

**Автор:** Акриш Таня
## Описание
Простое графическое приложение для конвертации валют с использованием актуальных курсов из внешнего API. Сохраняет историю конвертаций в JSON-файл.

## Как получить API-ключ
1. Перейдите на сайт [exchangerate-api.com](https://www.exchangerate-api.com)
2. Нажмите **"Get Free API Key"**
3. Введите email и подтвердите регистрацию
4. Скопируйте полученный ключ
5. В коде замените `YOUR_API_KEY` на этот ключ

## Установка и запуск
```bash
# Клонирование репозитория
git clone https://github.com/qw1n1337/currency-converter.git
cd currency-converter

# Установка зависимостей
pip install requests

# Запуск
python currency_converter.py

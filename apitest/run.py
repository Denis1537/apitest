from flask import Flask, jsonify
from app.models.database import db
from app.models.country import Country
from app.models.city import City
from app.routes.countries import countries_bp
from app.routes.cities import cities_bp

app = Flask(__name__)

app.register_blueprint(countries_bp)
app.register_blueprint(cities_bp)


@app.before_request
def before_request():
    try:
        if db.is_closed():
            db.connect()
    except Exception as e:
        return jsonify({'error': f'Database connection failed: {str(e)}'}), 500


@app.after_request
def after_request(response):
    try:
        if not db.is_closed():
            db.close()
    except:
        pass
    return response


# Обработчик ошибок для базы данных
@app.errorhandler(500)
def handle_database_error(e):
    return jsonify({'error': 'Database connection error. Please check if database server is running.'}), 500


if __name__ == '__main__':
    try:
        db.connect()
        db.create_tables([Country, City], safe=True)
        print(" Таблицы созданы успешно")
        print(" Сервер запущен на http://127.0.0.1:5000")
        print("\n Доступные эндпоинты:")
        print("  GET  /countries - Все страны")
        print("  POST /countries - Добавить страну")
        print("  GET  /countries/{id} - Страна по ID")
        print("  GET  /cities - Все города")
        print("  POST /countries/{id}/cities - Добавить город")
        print("  GET  /countries/{id}/cities - Города страны")
        print("  GET  /cities/capitals - Все столицы")
        print("  GET  /countries/continent/{name} - Страны по континенту")
    except Exception as e:
        print(f" Ошибка при создании таблиц: {e}")
        print(" Попробуйте использовать SQLite версию")

    app.run(debug=True, host='0.0.0.0', port=5000)
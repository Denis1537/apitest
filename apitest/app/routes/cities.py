from flask import Blueprint, request, jsonify
from playhouse.shortcuts import model_to_dict
from app.models.country import Country
from app.models.city import City
from app.utils.validators import validate_city_data

cities_bp = Blueprint('cities', __name__)

@cities_bp.route('/cities', methods=['GET'])
def get_cities():
    try:
        cities = City.select()
        return jsonify([model_to_dict(city) for city in cities])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@cities_bp.route('/countries/<int:country_id>/cities', methods=['POST'])
def add_city(country_id):
    try:
        country = Country.get_or_none(Country.id == country_id)
        if not country:
            return jsonify({'error': 'Страна не найдена'}), 404

        data = request.get_json()
        if not data:
            return jsonify({'error': 'Нет данных'}), 400

        errors = validate_city_data(data)
        if errors:
            return jsonify({'errors': errors}), 400

        is_capital = data.get('isCapital', False)
        if isinstance(is_capital, str):
            is_capital = is_capital.lower() in ['true', '1']

        city = City.create(
            country=country,
            name=data['name'],
            isCapital=is_capital
        )
        return jsonify(model_to_dict(city)), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@cities_bp.route('/cities/capitals', methods=['GET'])
def get_capitals():
    try:
        capitals = City.select().where(City.isCapital == True)
        return jsonify([model_to_dict(city) for city in capitals])
    except Exception as e:
        return jsonify({'error': str(e)}), 500
from flask import Blueprint, request, jsonify
from playhouse.shortcuts import model_to_dict
from app.models.country import Country
from app.models.city import City
from app.utils.validators import validate_country_data

countries_bp = Blueprint('countries', __name__)

@countries_bp.route('/countries', methods=['GET'])
def get_countries():
    try:
        countries = Country.select()
        return jsonify([model_to_dict(country) for country in countries])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@countries_bp.route('/countries', methods=['POST'])
def add_country():
    try:
        data = request.get_json()
        if not data:
            return jsonify({'error': 'Нет данных'}), 400

        errors = validate_country_data(data)
        if errors:
            return jsonify({'errors': errors}), 400

        country = Country.create(
            name=data['name'],
            population=int(data['population']),
            continent=data['continent']
        )
        return jsonify(model_to_dict(country)), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@countries_bp.route('/countries/<int:country_id>', methods=['GET'])
def get_country(country_id):
    try:
        country = Country.get_or_none(Country.id == country_id)
        if country:
            return jsonify(model_to_dict(country))
        return jsonify({'error': 'Страна не найдена'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@countries_bp.route('/countries/<int:country_id>/cities', methods=['GET'])
def get_country_cities(country_id):
    try:
        country = Country.get_or_none(Country.id == country_id)
        if not country:
            return jsonify({'error': 'Страна не найдена'}), 404

        cities = City.select().where(City.country == country)
        return jsonify([model_to_dict(city) for city in cities])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@countries_bp.route('/countries/continent/<continent_name>', methods=['GET'])
def get_countries_by_continent(continent_name):
    try:
        countries = Country.select().where(Country.continent == continent_name)
        return jsonify([model_to_dict(country) for country in countries])
    except Exception as e:
        return jsonify({'error': str(e)}), 500
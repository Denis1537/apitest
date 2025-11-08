def validate_country_data(data):
    errors = []

    if not data.get('name'):
        errors.append('Название страны обязательно')
    if not data.get('population'):
        errors.append('Население обязательно')
    if not data.get('continent'):
        errors.append('Континент обязателен')

    try:
        population = int(data.get('population', 0))
        if population < 0:
            errors.append('Население не может быть отрицательным')
    except ValueError:
        errors.append('Население должно быть числом')

    return errors


def validate_city_data(data):
    errors = []

    if not data.get('name'):
        errors.append('Название города обязательно')

    if 'isCapital' in data:
        if data['isCapital'].lower() not in ['true', 'false', '1', '0']:
            errors.append('isCapital должен быть true/false')

    return errors
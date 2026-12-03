import re
from http import HTTPStatus

from flask import Blueprint, jsonify, request, url_for

from yacut.models import URLMap, get_unique_short_id

api_bp = Blueprint('api', __name__)

ALREADY_EXISTS = 'Предложенный вариант короткой ссылки уже существует.'

CUSTOM_ID_PATTERN = re.compile(r'^[A-Za-z0-9]{1,16}$')


@api_bp.route('/api/id/', methods=['POST'])
def create_id():
    data = request.get_json(silent=True)
    if data is None:
        return jsonify(
            {'message': 'Отсутствует тело запроса'}
        ), HTTPStatus.BAD_REQUEST

    url = data.get('url')
    if not url:
        return jsonify(
            {'message': '"url" является обязательным полем!'}
        ), HTTPStatus.BAD_REQUEST

    custom_id = data.get('custom_id')
    if custom_id:
        if not CUSTOM_ID_PATTERN.match(custom_id):
            return jsonify(
                {'message': 'Указано недопустимое имя для короткой ссылки'}
            ), HTTPStatus.BAD_REQUEST
        if URLMap.get(custom_id) or custom_id == 'files':
            return jsonify({'message': ALREADY_EXISTS}), HTTPStatus.BAD_REQUEST
        short_id = custom_id
    else:
        short_id = get_unique_short_id()

    url_map = URLMap.create(url, short_id)
    short_link = url_for(
        'yacut.redirect_view', short=url_map.short, _external=True
    )
    return jsonify(
        {'url': url_map.original, 'short_link': short_link}
    ), HTTPStatus.CREATED


@api_bp.route('/api/id/<string:short_id>/', methods=['GET'])
def get_original_url(short_id):
    url_map = URLMap.get(short_id)
    if url_map is None:
        return jsonify(
            {'message': 'Указанный id не найден'}
        ), HTTPStatus.NOT_FOUND
    return jsonify({'url': url_map.original}), HTTPStatus.OK

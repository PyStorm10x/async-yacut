from flask import render_template, request
from werkzeug.exceptions import HTTPException


def register_error_handlers(app):

    @app.errorhandler(HTTPException)
    def handle_http_exception(error):
        if request.path.startswith('/api'):
            return {'message': error.description}, error.code
        template = f'errors/{error.code}.html'
        try:
            return render_template(template), error.code
        except Exception:
            return render_template('errors/500.html'), 500

from flask_wtf import FlaskForm
from wtforms import MultipleFileField, StringField, URLField
from wtforms.validators import DataRequired, Length, Optional, Regexp, url

RESERVED = ('files', 'api')


class URLMapForm(FlaskForm):
    original_link = URLField(
        'Длинная ссылка',
        validators=[
            DataRequired(message='Укажите ссылку'),
            url(message='Введите корректный URL'),
        ],
        render_kw={'placeholder': 'Длинная ссылка'},
    )
    custom_id = StringField(
        'Ваш вариант короткой ссылки',
        validators=[
            Optional(),
            Length(max=16, message='Не длиннее 16 символов'),
            Regexp(r'^[A-Za-z0-9]+$',
                   message='Указано недопустимое имя для короткой ссылки'),
        ],
        render_kw={'placeholder': 'Ваш вариант короткой ссылки'},
    )


class FilesForm(FlaskForm):
    files = MultipleFileField(
        'Файлы',
        validators=[DataRequired(message='Загрузите хотя бы один файл')],
        render_kw={'multiple': True},
    )

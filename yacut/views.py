from flask import Blueprint, abort, flash, redirect, render_template, url_for

from yacut.forms import FilesForm, URLMapForm
from yacut.models import URLMap, get_unique_short_id
from yacut.yandex_disk import DiskAPIError, upload_files

yacut_bp = Blueprint('yacut', __name__)


@yacut_bp.route('/', methods=['GET', 'POST'])
def index_view():
    form = URLMapForm()
    short_link = None
    if form.validate_on_submit():
        custom_id = form.custom_id.data or get_unique_short_id()
        if URLMap.get(custom_id) or custom_id in ('files', 'api'):
            flash('Предложенный вариант короткой ссылки уже существует.')
            return render_template('index.html', form=form)
        url_map = URLMap.create(form.original_link.data, custom_id)
        short_link = url_for(
            'yacut.redirect_view', short=url_map.short, _external=True
        )
    return render_template('index.html', form=form, short_link=short_link)


@yacut_bp.route('/<string:short>')
def redirect_view(short):
    url_map = URLMap.get(short)
    if url_map is None:
        abort(404)
    return redirect(url_map.original)


@yacut_bp.route('/files', methods=['GET', 'POST'])
async def files_view():
    form = FilesForm()
    results = []
    if form.validate_on_submit():
        try:
            uploaded = await upload_files(form.files.data)
        except DiskAPIError as error:
            flash(f'Ошибка Яндекс Диска: {error}')
            return render_template('files.html', form=form)
        for filename, public_url in uploaded:
            url_map = URLMap.create(public_url, get_unique_short_id())
            short_link = url_for(
                'yacut.redirect_view', short=url_map.short, _external=True
            )
            results.append({'filename': filename, 'short_link': short_link})
    return render_template('files.html', form=form, results=results)

from datetime import datetime
from pathlib import Path
from secrets import token_urlsafe

from flask import Flask, render_template, session

from config import Config

from .extensions import db
from .seed import PROFILE, sync_projects


def ensure_database_storage(app):
    database_uri = app.config.get('SQLALCHEMY_DATABASE_URI', '')

    if not database_uri.startswith('sqlite:///') or database_uri == 'sqlite:///:memory:':
        return

    sqlite_path = database_uri.removeprefix('sqlite:///')
    if sqlite_path == '/tmp/portfolio.db':
        return

    Path(sqlite_path).parent.mkdir(parents=True, exist_ok=True)


def create_app(config_class=Config):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(config_class)
    ensure_database_storage(app)

    db.init_app(app)

    from .blueprints.api import api_bp
    from .blueprints.main import main_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(api_bp, url_prefix='/api')

    with app.app_context():
        db.create_all()
        sync_projects(db)

    @app.context_processor
    def inject_globals():
        if 'csrf_token' not in session:
            session['csrf_token'] = token_urlsafe(24)

        return {
            'site_profile': PROFILE,
            'current_year': datetime.utcnow().year,
            'csrf_token': session['csrf_token'],
            'is_admin_authenticated': bool(session.get('is_admin_authenticated')),
        }

    @app.errorhandler(404)
    def not_found(error):
        return render_template('errors/404.html'), 404

    @app.errorhandler(500)
    def internal_error(error):
        db.session.rollback()
        return render_template('errors/500.html'), 500

    return app

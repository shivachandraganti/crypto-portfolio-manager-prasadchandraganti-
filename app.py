from flask import Flask, render_template
from pathlib import Path
from config import DevelopmentConfig
from extensions import db, login_manager


def create_app():
    """Application factory"""
    app = Flask(__name__)

    # Ensure instance folder exists (use Flask's instance path with pathlib)
    instance_path = Path(app.instance_path)
    instance_path.mkdir(parents=True, exist_ok=True)

    # Load configuration
    app.config.from_object(DevelopmentConfig)

    # Initialize extensions with app
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'

    # Register blueprints
    from routes.auth import auth_bp
    from routes.portfolio_routes import portfolio_bp
    app.register_blueprint(auth_bp)
    app.register_blueprint(portfolio_bp)

    # Import models and create tables inside app context
    with app.app_context():
        from models.user import User
        from models.portfolio import Portfolio

        @login_manager.user_loader
        def load_user(user_id):
            return User.query.get(int(user_id))

        db.create_all()

    # Home route
    @app.route('/')
    def home():
        return render_template('index.html')

    return app


if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)

from flask import Flask, render_template
from flask_cors import CORS
from .routes.scan import scan_bp
from .routes.report import report_bp
from .routes.auth import auth_bp        

def create_app():
    app = Flask(
        __name__,
        template_folder='../../frontend/templates',
        static_folder='../../frontend/static'
    )

    CORS(app)

    app.register_blueprint(scan_bp,   url_prefix='/api')
    app.register_blueprint(report_bp, url_prefix='/api')
    app.register_blueprint(auth_bp,   url_prefix='/api')   # ← add this


    @app.route('/')
    def home():
        return render_template('index.html')

    @app.route('/dashboard')
    def dashboard():
        return render_template('dashboard.html')

    @app.route('/report')
    def report_page():
        return render_template('report.html')

    return app
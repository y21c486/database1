from flask import Flask, render_template

from .views import main_view

def create_app():

    app = Flask(__name__)
    
    app.register_blueprint(main_view.main_bp)

    return app

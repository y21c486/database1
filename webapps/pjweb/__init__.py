from flask import Flask, render_template

from .views import data_view_sh, main_view, total_view

def create_app():

    app = Flask(__name__)
    
    app.register_blueprint(main_view.main_bp)
    app.register_blueprint(data_view_sh.data_bp)
    app.register_blueprint(total_view.total_bp)
    
    return app

from flask import Flask, render_template

<<<<<<< HEAD
from .views import data_view_sh, main_view, total_view
=======
from .views import data_view_sh, main_view, data_view_leo
>>>>>>> c6cce0200382da219b544565da18b404ba1ecf16

def create_app():

    app = Flask(__name__)
    
    app.register_blueprint(main_view.main_bp)
    app.register_blueprint(data_view_sh.data_bp)
<<<<<<< HEAD
    app.register_blueprint(total_view.total_bp)
    
=======
    app.register_blueprint(data_view_leo.data_leo_bp)
>>>>>>> c6cce0200382da219b544565da18b404ba1ecf16
    return app

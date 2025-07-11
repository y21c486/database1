from flask import Flask, render_template

from .views import data_view_sh, main_view, data_view_leo, data_view_st, total_view, data_view_lim

def create_app():

    app = Flask(__name__)
    
    app.register_blueprint(main_view.main_bp)
    app.register_blueprint(data_view_sh.data_bp)
    app.register_blueprint(total_view.total_bp)
    app.register_blueprint(data_view_leo.data_leo_bp)
    app.register_blueprint(data_view_st.data_st_bp)
    app.register_blueprint(data_view_lim.data_lim_bp)

    return app


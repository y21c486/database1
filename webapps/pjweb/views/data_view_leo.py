from flask import Blueprint
from flask import render_template, redirect, url_for
from flask import request

import os
from pathlib import Path
import math
import pandas as pd

import yfinance as yf
from ..db import data_util

data_leo_bp = Blueprint('data_leo', __name__, url_prefix='/data')

@data_leo_bp.route('/safety_graph', methods=['GET'])
def safety_graph():
    return redirect(url_for('main.index'))

@data_leo_bp.route('/safety_table', methods=['GET'])
def safety_table():
    bp_path = data_leo_bp.root_path
    root_path = Path(bp_path).parent
    safety_path = os.path.join(root_path, 'templates/data_files', 'safety_mean.csv')
    kid_path = os.path.join(root_path, 'templates/data_files', 'kids_accident_resort.csv')
    crash_path = os.path.join(root_path, 'templates/data_files', 'car_crash_2024.csv')
    crime_path = os.path.join(root_path, 'templates/data_files', 'seoul_crime_normal.csv')
    police_path = os.path.join(root_path, 'templates/data_files', 'police_normal.csv')
    cctv_path = os.path.join(root_path, 'templates/data_files', 'seoul_cctv_normal.csv')
    fire_path = os.path.join(root_path, 'templates/data_files', 'firegeneration_2024.csv')
    level_path = os.path.join(root_path, 'templates/data_files', 'safety_sum_normal.csv')

    safety_df = pd.read_csv(safety_path)
    kid_df = pd.read_csv(kid_path)
    crash_df = pd.read_csv(crash_path)
    crime_df = pd.read_csv(crime_path)
    police_df = pd.read_csv(police_path)
    cctv_df = pd.read_csv(cctv_path)
    fire_df = pd.read_csv(fire_path)
    level_df = pd.read_csv(level_path)

    dfs = [safety_df, kid_df, crash_df, crime_df, police_df, cctv_df, fire_df, level_df]

    return render_template(
        'data_files/safety_table.html',
        dfs=dfs,
        safety_table = safety_df.to_dict(orient='records'), 
        kid_table = kid_df.to_dict(orient='records'),
        crash_table = crash_df.to_dict(orient='records'),
        crime_table = crime_df.to_dict(orient='records'),
        police_table = police_df.to_dict(orient='records'),
        cctv_table = cctv_df.to_dict(orient='records'),
        fire_table = fire_df.to_dict(orient='records'),
        level_table = level_df.to_dict(orient='records'),

        columns_safety=safety_df.columns,
        columns_kid = kid_df.columns,
        columns_crash = crash_df.columns,
        columns_crime = crime_df.columns,
        columns_police = police_df.columns,
        columns_cctv = cctv_df.columns,
        columns_fire = fire_df.columns,
        columns_level = level_df.columns)




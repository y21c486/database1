from flask import Blueprint
from flask import render_template, redirect, url_for
from flask import request

import os
from pathlib import Path
import math
import pandas as pd
import json
import folium

import yfinance as yf
from ..db import data_util

data_leo_bp = Blueprint('data_leo', __name__, url_prefix='/data')

@data_leo_bp.route('/safety_graph', methods=['GET'])
def safety_graph():

    bp_path1 = data_leo_bp.root_path
    root_path1 = Path(bp_path1).parent
    file_path1 = os.path.join(root_path1, 'data_files', 'gu-location.csv')
    gu_location = pd.read_csv(file_path1)


    bp_path2 = data_leo_bp.root_path
    root_path2 = Path(bp_path2).parent
    file_path2 = os.path.join(root_path2, 'data_files', 'seoul_municipalities_geo.json')
    with open(file_path2, 'rt', encoding='utf-8') as f:
        seoul_geo = json.load(f)


    bp_path = data_leo_bp.root_path
    root_path = Path(bp_path).parent
    file_path = os.path.join(root_path, 'templates/data_files', 'safety_normal.csv')
    safety_chart_df = pd.read_csv(file_path)


    m = folium.Map(location=[37.566764, 126.978266], zoom_start=11, tiles="CartoDB positron")

    folium.Choropleth(
    geo_data=seoul_geo,
    name="seoul_gu",
    data=safety_chart_df,
    columns=["자치구", "전체합계"],
    key_on="properties.name",
    fill_color="Blues",
    fill_opacity=0.7,
    line_opacity=0.2,
    legend_name="parenting",
    ).add_to(m)

    for row in gu_location.values:
        mask = safety_chart_df['자치구'] == row[0]
        total_count = safety_chart_df[mask]['전체합계'].values[0]
        total_count = round(total_count, 2)
        html = f"""<h4 style='color:blue'>{row[0]}<br> 점수 : {total_count}</h4>"""
        popup = folium.Popup(html, max_width=30)
        folium.Marker([row[1], row[2]], popup=popup).add_to(m)

    folium.LayerControl().add_to(m)

    map_html = m._repr_html_()



    safety_gu = safety_chart_df['자치구'].tolist()
    safety_mask = safety_chart_df['자치구'] == safety_gu
    safety_data = (safety_chart_df[safety_mask]['전체합계'] * 10).tolist()

    return render_template('data_files/safety_graph.html', map_html=map_html, safety_gu=safety_gu, safety_data=safety_data)    


@data_leo_bp.route('/safety_chart', methods=['GET'])
def safety_chart():

    bp_path = data_leo_bp.root_path
    root_path = Path(bp_path).parent
    file_path = os.path.join(root_path, 'templates/data_files', 'safety_normal.csv')
    safety_chart_df = pd.read_csv(file_path)

    safety_gu = safety_chart_df['자치구'].tolist()
    safety_col = safety_chart_df.columns[1:7].str.replace("정규화_","").tolist()
    safety_dict_list = safety_chart_df.iloc[:, 0:7].to_dict(orient='records')

    selected_gu = request.args.get('gu', '강남구')

    safety_list = None
    for row in safety_dict_list:
        if row['자치구'] == selected_gu:
            safety_list = row
            break   

    if safety_list:
        data_values = [v * 100 for k, v in safety_list.items() if k != '자치구']
    else:
        data_values = []

    return render_template(
        'data_files/safety_chart.html',
        safety_gu=safety_gu,
        safety_col=safety_col,
        data_values=data_values,
        selected_gu=selected_gu
    )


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




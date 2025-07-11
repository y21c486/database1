from flask import Blueprint
from flask import render_template, redirect, url_for
from flask import request

import os
from pathlib import Path
import math
import pandas as pd

import yfinance as yf
from ..db import data_util
import folium
import json
data_lim_bp = Blueprint('data_lim', __name__, url_prefix='/data')


#교통-----------------------------------------------------------------------------
@data_lim_bp.route('/transportation_table_db', methods=['GET'])
def transportation_table_db():
    rows = data_util.select_transportation()
    df_transportation = pd.DataFrame(rows, columns=['자치구', '대여소 개수 순위', '정류장 수 순위', '지하철역 수 순위', '교통문화지수 순위', '전체합계', '전체순위'])

    rows = data_util.select_bicycle()
    df_bicycle = pd.DataFrame(rows, columns=['자치구', '대여소개수', '순위', '정규화_대여소개수'])

    rows = data_util.select_bus()
    df_bus = pd.DataFrame(rows, columns=['자치구','정류장수','순위','정규화_정류장수'])

    rows = data_util.select_metro()
    df_metro = pd.DataFrame(rows, columns=['자치구', '지하철역_수', '순위', '정규화_지하철역수'])

    rows = data_util.select_traffic()
    df_traffic = pd.DataFrame(rows, columns=['자치구', '교통문화지수', '순위', '정규화_교통문화지수'])
    return render_template('data/transportation_table.html', dfs=[df_transportation, df_bicycle, df_bus, df_metro, df_traffic])

@data_lim_bp.route('/transportation_chart', methods=['GET'])
def transportation_chart():

    bp_path = data_lim_bp.root_path
    root_path = Path(bp_path).parent
    file_path = os.path.join(root_path, 'templates/data_files', 'Transportation_nor.csv')
    safety_chart_df = pd.read_csv(file_path)

    safety_gu = safety_chart_df['자치구'].tolist()
    safety_col = safety_chart_df.columns[1:5].str.replace("정규화_", "").tolist()
    safety_dict_list = safety_chart_df.iloc[:, 0:5].to_dict(orient='records')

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
        'data/Transportation_chart.html',
        safety_gu=safety_gu,
        safety_col=safety_col,
        data_values=data_values,
        selected_gu=selected_gu
    )

@data_lim_bp.route("/transportation_graph", methods=['GET'])
def transportation_graph():

    bp_path = data_lim_bp.root_path
    root_path = Path(bp_path).parent
    file_path = os.path.join(root_path, 'templates/data_files', 'Transportation_nor.csv')
    culture_bar_df = pd.read_csv(file_path)

    culture_gu = culture_bar_df['자치구'].tolist()
    culture_mask = culture_bar_df['자치구'] == culture_gu
    culture_data = (culture_bar_df[culture_mask]['전체합계'] * 10).tolist()
    
    ##############################################

    bp_path1 = data_lim_bp.root_path
    root_path1 = Path(bp_path1).parent
    file_path1 = os.path.join(root_path1, 'data_files', 'gu-location.csv')
    gu_location = pd.read_csv(file_path1)


    bp_path2 = data_lim_bp.root_path
    root_path2 = Path(bp_path2).parent
    file_path2 = os.path.join(root_path2, 'data_files', 'seoul_municipalities_geo.json')
    with open(file_path2, 'rt', encoding='utf-8') as f:
        seoul_geo = json.load(f)

    bp_path3 = data_lim_bp.root_path
    root_path3 = Path(bp_path3).parent
    file_path3 = os.path.join(root_path3, 'data_files', 'transportation_nor.csv')
    total = pd.read_csv(file_path3)

    m = folium.Map(location=[37.566764, 126.978266], zoom_start=11, tiles='CartoDB positron')

    folium.Choropleth(
        geo_data=seoul_geo,
        name="seoul_gu",
        data=total,
        columns=["자치구", "전체합계"],
        key_on="properties.name",
        fill_color="YlGn",
        fill_opacity=0.7,
        line_opacity=0.2,
        legend_name="parenting",
    ).add_to(m)

    for row in gu_location.values:
        mask = total['자치구'] == row[0]
        total_count = total[mask]['전체합계'].values[0]
        total_count = round(total_count, 2)
        html = f"""<h4 style='color:blue'>{row[0]}<br> 점수 : {total_count}</h4>"""
        popup = folium.Popup(html, max_width=30)
        folium.Marker([row[1], row[2]], popup=popup).add_to(m)

    folium.LayerControl().add_to(m)

    map_html = m._repr_html_()




    total_gu = total['자치구'].tolist()
    
    print("--------------------------->", total_gu)
    total_col = total.columns[1:7].str.replace("_정규화_총합계","").tolist()
    total_dict_list = total.iloc[:, 0:7].to_dict(orient='records')

    top_3_dict = total_dict_list[:3]

    # selected_gu = request.args.get('gu', '강남구')

    data_values_list = []
    for row in top_3_dict:
        data_values = [round(v * 100, 0) for k, v in row.items() if k !='자치구']
        data_values_list.append(data_values)
        
    
    print(data_values_list)


    ##############################################

    return render_template('data/transportation_graph.html', culture_gu=culture_gu, culture_data=culture_data, map_html=map_html, total_gu=total_gu, data_values_list=data_values_list, total_col=total_col)



# 생활-------------------------------------------------------------------------------------
@data_lim_bp.route('/livability_graph', methods=['GET'])
def livability_graph():
    bp_path = data_lim_bp.root_path
    root_path = Path(bp_path).parent
    file_path = os.path.join(root_path, 'templates/data_files/livability', 'livability_nor.csv')
    livability_chart_df = pd.read_csv(file_path)

    safety_gu = livability_chart_df['자치구'].tolist()
    safety_mask = livability_chart_df['자치구'] == safety_gu
    safety_data = (livability_chart_df[safety_mask]['전체합계'] * 10).tolist()

    ##############################################

    bp_path1 = data_lim_bp.root_path
    root_path1 = Path(bp_path1).parent
    file_path1 = os.path.join(root_path1, 'data_files', 'gu-location.csv')
    gu_location = pd.read_csv(file_path1)


    bp_path2 = data_lim_bp.root_path
    root_path2 = Path(bp_path2).parent
    file_path2 = os.path.join(root_path2, 'data_files', 'seoul_municipalities_geo.json')
    with open(file_path2, 'rt', encoding='utf-8') as f:
        seoul_geo = json.load(f)

    bp_path3 = data_lim_bp.root_path
    root_path3 = Path(bp_path3).parent
    file_path3 = os.path.join(root_path3, 'data_files', 'livability_nor.csv')
    total = pd.read_csv(file_path3)

    m = folium.Map(location=[37.566764, 126.978266], zoom_start=11, tiles='CartoDB positron')

    folium.Choropleth(
        geo_data=seoul_geo,
        name="seoul_gu",
        data=total,
        columns=["자치구", "전체합계"],
        key_on="properties.name",
        fill_color="OrRd",
        fill_opacity=0.7,
        line_opacity=0.2,
        legend_name="parenting",
    ).add_to(m)

    for row in gu_location.values:
        mask = total['자치구'] == row[0]
        total_count = total[mask]['전체합계'].values[0]
        total_count = round(total_count, 2)
        html = f"""<h4 style='color:blue'>{row[0]}<br> 점수 : {total_count}</h4>"""
        popup = folium.Popup(html, max_width=30)
        folium.Marker([row[1], row[2]], popup=popup).add_to(m)

    folium.LayerControl().add_to(m)

    map_html = m._repr_html_()




    total_gu = total['자치구'].tolist()
    
    print("--------------------------->", total_gu)
    total_col = total.columns[1:7].str.replace("_정규화_총합계","").tolist()
    total_dict_list = total.iloc[:, 0:7].to_dict(orient='records')

    top_3_dict = total_dict_list[:3]

    # selected_gu = request.args.get('gu', '강남구')

    data_values_list = []
    for row in top_3_dict:
        data_values = [round(v * 100, 0) for k, v in row.items() if k !='자치구']
        data_values_list.append(data_values)
        
    
    print(data_values_list)


    ##############################################

    return render_template('data/livability_graph.html', safety_gu=safety_gu, safety_data=safety_data, map_html=map_html, total_gu=total_gu, data_values_list=data_values_list, total_col=total_col)    


@data_lim_bp.route('/livability_chart', methods=['GET'])
def livability_chart():

    bp_path = data_lim_bp.root_path
    root_path = Path(bp_path).parent
    file_path = os.path.join(root_path, 'templates/data_files/livability', 'livability_nor.csv')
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
        'data/livability_chart.html',
        safety_gu=safety_gu,
        safety_col=safety_col,
        data_values=data_values,
        selected_gu=selected_gu
    )



@data_lim_bp.route('/livability', methods=['GET'])
def livability_table():
    bp_path = data_lim_bp.root_path
    root_path = Path(bp_path).parent
    livability_path = os.path.join(root_path, 'templates/data_files/livability', 'livability.csv')
    apt_path = os.path.join(root_path, 'templates/data_files/livability', 'apt_price_table.csv')
    fin_path = os.path.join(root_path, 'templates/data_files/livability', 'financial_table.csv')
    green_path = os.path.join(root_path, 'templates/data_files/livability', 'green_table.csv')
    machine_path = os.path.join(root_path, 'templates/data_files/livability', 'machine_table.csv')
    park_path = os.path.join(root_path, 'templates/data_files/livability', 'park_table.csv')
    worker_path = os.path.join(root_path, 'templates/data_files/livability', 'worker_table.csv')
   
    livability_df = pd.read_csv(livability_path)
    apt_df = pd.read_csv(apt_path)
    fin_df = pd.read_csv(fin_path)
    green_df = pd.read_csv(green_path)
    machine_df = pd.read_csv(machine_path)
    park_df = pd.read_csv(park_path)
    worker_df = pd.read_csv(worker_path)
  
    dfs = [livability_df ,apt_df, fin_df, green_df, machine_df, park_df, worker_df]

    return render_template(
        'data/livability_table.html',
        dfs=dfs,
        # livability_table = livability_df.to_dict(orient='records'),
        # apt_table = apt_df.to_dict(orient='records'), 
        # fin_table = fin_df.to_dict(orient='records'),
        # green_table = green_df.to_dict(orient='records'),
        # machine_table = machine_df.to_dict(orient='records'),
        # park_table = park_df.to_dict(orient='records'),
        # worker_table = worker_df.to_dict(orient='records'),
        
        # columns_livability=livability_df.columns,
        # columns_apt=apt_df.columns,
        # columns_fin = fin_df.columns,
        # columns_green = green_df.columns,
        # columns_machine = machine_df.columns,
        # columns_park = park_df.columns,
        # columns_worker = worker_df.columns
    )

@data_lim_bp.route("/", methods=['GET'])
def index():

    bp_path1 = data_lim_bp.root_path
    root_path1 = Path(bp_path1).parent
    file_path1 = os.path.join(root_path1, 'data_files', 'gu-location.csv')
    gu_location = pd.read_csv(file_path1)


    bp_path2 = data_lim_bp.root_path
    root_path2 = Path(bp_path2).parent
    file_path2 = os.path.join(root_path2, 'data_files', 'seoul_municipalities_geo.json')
    with open(file_path2, 'rt', encoding='utf-8') as f:
        seoul_geo = json.load(f)

    bp_path3 = data_lim_bp.root_path
    root_path3 = Path(bp_path3).parent
    file_path3 = os.path.join(root_path3, 'data_files', 'total_nor.csv')
    total = pd.read_csv(file_path3)

    m = folium.Map(location=[37.566764, 126.978266], zoom_start=11)

    folium.Choropleth(
    geo_data=seoul_geo,
    name="seoul_gu",
    data=total,
    columns=["자치구", "자치구_정규화_총합계"],
    key_on="properties.name",
    fill_color="RdPu",
    fill_opacity=0.7,
    line_opacity=0.2,
    legend_name="parenting",
    ).add_to(m)

    for row in gu_location.values:
        mask = total['자치구'] == row[0]
        total_count = total[mask]['자치구_정규화_총합계'].values[0]
        total_count = round(total_count, 2)
        html = f"""<h4 style='color:blue'>{row[0]}<br> 점수 : {total_count}</h4>"""
        popup = folium.Popup(html, max_width=30)
        folium.Marker([row[1], row[2]], popup=popup).add_to(m)

    folium.LayerControl().add_to(m)

    map_html = m._repr_html_()

    #####################################################

    bp_path1 = data_lim_bp.root_path
    root_path1 = Path(bp_path1).parent
    file_path1 = os.path.join(root_path1, 'data_files', 'gu-location.csv')
    gu_location = pd.read_csv(file_path1)


    bp_path2 = data_lim_bp.root_path
    root_path2 = Path(bp_path2).parent
    file_path2 = os.path.join(root_path2, 'data_files', 'seoul_municipalities_geo.json')
    with open(file_path2, 'rt', encoding='utf-8') as f:
        seoul_geo = json.load(f)

    bp_path3 = data_lim_bp.root_path
    root_path3 = Path(bp_path3).parent
    file_path3 = os.path.join(root_path3, 'data_files', 'total_nor.csv')
    total = pd.read_csv(file_path3)

    m = folium.Map(location=[37.566764, 126.978266], zoom_start=11)

    folium.Choropleth(
        geo_data=seoul_geo,
        name="seoul_gu",
        data=total,
        columns=["자치구", "자치구_정규화_총합계"],
        key_on="properties.name",
        fill_color="RdPu",
        fill_opacity=0.7,
        line_opacity=0.2,
        legend_name="parenting",
    ).add_to(m)

    for row in gu_location.values:
        mask = total['자치구'] == row[0]
        total_count = total[mask]['자치구_정규화_총합계'].values[0]
        total_count = round(total_count, 2)
        html = f"""<h4 style='color:blue'>{row[0]}<br> 점수 : {total_count}</h4>"""
        popup = folium.Popup(html, max_width=30)
        folium.Marker([row[1], row[2]], popup=popup).add_to(m)

    folium.LayerControl().add_to(m)

    map_html = m._repr_html_()




    total_gu = total['자치구'].tolist()
    
    print("--------------------------->", total_gu)
    total_col = total.columns[1:7].str.replace("_정규화_총합계","").tolist()
    total_dict_list = total.iloc[:, 0:7].to_dict(orient='records')

    top_3_dict = total_dict_list[:3]

    # selected_gu = request.args.get('gu', '강남구')

    data_values_list = []
    for row in top_3_dict:
        data_values = [round(v * 100, 0) for k, v in row.items() if k !='자치구']
        data_values_list.append(data_values)
        
    
    print(data_values_list)





    return render_template('data/livability_graph', map_html=map_html, total_gu=total_gu, data_values_list=data_values_list, total_col=total_col)
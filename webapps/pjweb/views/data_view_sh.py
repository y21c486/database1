from flask import Blueprint
from flask import render_template, redirect, url_for
from flask import request

import os
from pathlib import Path
import math

import pandas as pd
import json
import folium

from ..db import data_util

data_bp = Blueprint('data', __name__, url_prefix="/data")

@data_bp.route('health-from-db', methods=['GET'])
def health_from_db():
    rows = data_util.select_health()
    df_health = pd.DataFrame(rows, columns=['자치구', '의사수', '산부인과수', '소아청소년과수', '보건소개수', '정신건강증진기관수', '미충족의료율', '총합계', '평균', '전체순위'])

    rows = data_util.select_pedia()
    df_pedia = pd.DataFrame(rows, columns=['자치구', '소아청소년과수', '순위'])

    rows = data_util.select_obstet()
    df_obstet = pd.DataFrame(rows, columns=['자치구', '산부인과수', '순위'])

    rows = data_util.select_center()
    df_center = pd.DataFrame(rows, columns=['자치구', '보건소', '보건분소', '보건지소', '보건소_총개수', '순위'])

    rows = data_util.select_mental()
    df_mental = pd.DataFrame(rows, columns=['자치구', '광역정신건강복지센터 수', '기초정신건강복지센터 수', '중독관리통합지원센터 수', '주간재활시설 수', '공동생활가정 수', '지역사회전환시설 수', '직업재활시설 수', '아동청소년정신건강지원시설 수', '중독자재활시설 수', '종합시설 수', '정신건강증진기관수_총합계', '순위'])

    rows = data_util.select_doctor()
    df_doctor = pd.DataFrame(rows, columns=['자치구', '인구_천명당_의사수', '순위'])

    rows = data_util.select_unmet()
    df_unmet = pd.DataFrame(rows, columns=['자치구', '미충족의료율', '순위'])

    return render_template('data/health.html', dfs=[df_health, df_pedia, df_obstet, df_center, df_mental, df_doctor, df_unmet])




@data_bp.route('culture-from-db', methods=['GET'])
def culture_from_db():
    rows = data_util.select_culture_rank()
    df_culture = pd.DataFrame(rows, columns=['자치구', '문화기반시설수', '공연장수', '도서관수', '공공체육시설수', '총합계', '평균', '전체순위'])

    rows = data_util.select_infra()
    df_infra = pd.DataFrame(rows, columns=['자치구', '십만명당_문화기반시설수', '순위'])

    rows = data_util.select_library()
    df_library = pd.DataFrame(rows, columns=['자치구', '도서관수', '순위'])

    rows = data_util.select_space()
    df_space = pd.DataFrame(rows, columns=['자치구', '공연장수', '순위'])

    rows = data_util.select_sports()
    df_sports = pd.DataFrame(rows, columns=['자치구', '공공체육시설수', '순위'])


    return render_template('data/culture.html', culture_dfs=[df_culture, df_infra, df_library, df_space, df_sports])



@data_bp.route("health-chart", methods=['GET'])
def health_chart():

    bp_path = data_bp.root_path
    root_path = Path(bp_path).parent
    file_path = os.path.join(root_path, 'data_files', 'health_nor.csv')
    health_chart_df = pd.read_csv(file_path)

    health_gu = health_chart_df['자치구'].tolist()
    health_col = health_chart_df.columns[1:7].str.replace("정규화_","").tolist()
    health_dict_list = health_chart_df.iloc[:, 0:7].to_dict(orient='records')

    selected_gu = request.args.get('gu', '강남구')

    health_list = None
    for row in health_dict_list:
        if row['자치구'] == selected_gu:
            health_list = row
            break
    
    data_values = [v * 100 for k, v in health_list.items() if k !='자치구']

    return render_template('data/health_chart.html', health_gu=health_gu, data_values=data_values, health_col=health_col, selected_gu=selected_gu)



@data_bp.route("culture-chart", methods=['GET'])
def culture_chart():

    bp_path = data_bp.root_path
    root_path = Path(bp_path).parent
    file_path = os.path.join(root_path, 'data_files', 'culture_nor.csv')
    culture_chart_df = pd.read_csv(file_path)

    culture_gu = culture_chart_df['자치구'].tolist()
    culture_col = culture_chart_df.columns[1:5].str.replace("정규화_","").tolist()
    culture_dict_list = culture_chart_df.iloc[:, 0:5].to_dict(orient='records')

    selected_gu = request.args.get('gu', '종로구')

    culture_list = None
    for row in culture_dict_list:
        if row['자치구'] == selected_gu:
            culture_list = row
            break
    
    data_values = [v * 100 for k, v in culture_list.items() if k !='자치구']

    return render_template('data/culture_chart.html', culture_gu=culture_gu, data_values=data_values, culture_col=culture_col, selected_gu=selected_gu)



@data_bp.route("health-bar-chart", methods=['GET'])
def health_bar_chart():

    bp_path1 = data_bp.root_path
    root_path1 = Path(bp_path1).parent
    file_path1 = os.path.join(root_path1, 'data_files', 'gu-location.csv')
    gu_location = pd.read_csv(file_path1)


    bp_path2 = data_bp.root_path
    root_path2 = Path(bp_path2).parent
    file_path2 = os.path.join(root_path2, 'data_files', 'seoul_municipalities_geo.json')
    with open(file_path2, 'rt', encoding='utf-8') as f:
        seoul_geo = json.load(f)

    
    bp_path3 = data_bp.root_path
    root_path3 = Path(bp_path3).parent
    file_path3 = os.path.join(root_path3, 'data_files', 'health_nor.csv')
    health_bar_df = pd.read_csv(file_path3)

    m = folium.Map(location=[37.566764, 126.978266], zoom_start=11, tiles="CartoDB positron")

    folium.Choropleth(
    geo_data=seoul_geo,
    name="seoul_gu",
    data=health_bar_df,
    columns=["자치구", "보건_정규화_총합계"],
    key_on="properties.name",
    fill_color="Purples",
    fill_opacity=0.7,
    line_opacity=0.2,
    legend_name="parenting",
    ).add_to(m)

    for row in gu_location.values:
        mask = health_bar_df['자치구'] == row[0]
        total_count = health_bar_df[mask]['보건_정규화_총합계'].values[0]
        total_count = round(total_count, 2)
        html = f"""<h4 style='color:blue'>{row[0]}<br> 점수 : {total_count}</h4>"""
        popup = folium.Popup(html, max_width=30)
        folium.Marker([row[1], row[2]], popup=popup).add_to(m)

    folium.LayerControl().add_to(m)

    map_html = m._repr_html_()



    health_gu = health_bar_df['자치구'].tolist()
    health_mask = health_bar_df['자치구'] == health_gu
    health_data = (health_bar_df[health_mask]['보건_정규화_총합계'] * 10).tolist()
    

    return render_template('data/health_bar_chart.html', map_html=map_html, health_gu=health_gu, health_data=health_data)


@data_bp.route("culture-bar-chart", methods=['GET'])
def culture_bar_chart():

    bp_path1 = data_bp.root_path
    root_path1 = Path(bp_path1).parent
    file_path1 = os.path.join(root_path1, 'data_files', 'gu-location.csv')
    gu_location = pd.read_csv(file_path1)


    bp_path2 = data_bp.root_path
    root_path2 = Path(bp_path2).parent
    file_path2 = os.path.join(root_path2, 'data_files', 'seoul_municipalities_geo.json')
    with open(file_path2, 'rt', encoding='utf-8') as f:
        seoul_geo = json.load(f)


    bp_path3 = data_bp.root_path
    root_path3 = Path(bp_path3).parent
    file_path3 = os.path.join(root_path3, 'data_files', 'culture_nor.csv')
    culture_bar_df = pd.read_csv(file_path3)



    m = folium.Map(location=[37.566764, 126.978266], zoom_start=11, tiles="CartoDB positron")

    folium.Choropleth(
    geo_data=seoul_geo,
    name="seoul_gu",
    data=culture_bar_df,
    columns=["자치구", "문화_정규화_총합계"],
    key_on="properties.name",
    fill_color="PuBuGn",
    fill_opacity=0.7,
    line_opacity=0.3,
    legend_name="parenting",
    ).add_to(m)

    for row in gu_location.values:
        mask = culture_bar_df['자치구'] == row[0]
        total_count = culture_bar_df[mask]['문화_정규화_총합계'].values[0]
        total_count = round(total_count, 2)
        html = f"""<h4 style='color:blue'>{row[0]}<br> 점수 : {total_count}</h4>"""
        popup = folium.Popup(html, max_width=30)
        folium.Marker([row[1], row[2]], popup=popup).add_to(m)

    folium.LayerControl().add_to(m)

    map_html = m._repr_html_()


    culture_gu = culture_bar_df['자치구'].tolist()
    culture_mask = culture_bar_df['자치구'] == culture_gu
    culture_data = (culture_bar_df[culture_mask]['문화_정규화_총합계'] * 10).tolist()
    

    return render_template('data/culture_bar_chart.html', map_html=map_html, culture_gu=culture_gu, culture_data=culture_data)


@data_bp.route("QnA", methods=['GET'])
def qna():

    bp_path = data_bp.root_path
    root_path = Path(bp_path).parent
    birth_path = os.path.join(root_path, 'data_files', 'birth_rate_rank.csv')
    pop_path = os.path.join(root_path, 'data_files', '2024_population.csv')
    sat_path = os.path.join(root_path, 'data_files', '2024_satisfaction.csv')

    birth_rate_df = pd.read_csv(birth_path)
    pop_df = pd.read_csv(pop_path)
    sat_df = pd.read_csv(sat_path)

    dfs=[birth_rate_df, pop_df, sat_df]

    return render_template('data/qna.html', dfs=dfs)


from flask import Blueprint, render_template

import os
from pathlib import Path
import math

import pandas as pd
import json
import folium

main_bp = Blueprint("main", __name__, url_prefix="/")

@main_bp.route("/", methods=['GET'])
def index():

    bp_path1 = main_bp.root_path
    root_path1 = Path(bp_path1).parent
    file_path1 = os.path.join(root_path1, 'data_files', 'gu-location.csv')
    gu_location = pd.read_csv(file_path1)


    bp_path2 = main_bp.root_path
    root_path2 = Path(bp_path2).parent
    file_path2 = os.path.join(root_path2, 'data_files', 'seoul_municipalities_geo.json')
    with open(file_path2, 'rt', encoding='utf-8') as f:
        seoul_geo = json.load(f)

    bp_path3 = main_bp.root_path
    root_path3 = Path(bp_path3).parent
    file_path3 = os.path.join(root_path3, 'data_files', 'total_nor.csv')
    total = pd.read_csv(file_path3)

    m = folium.Map(location=[37.566764, 126.978266], zoom_start=11, tiles="CartoDB positron")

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
    adjustments = {
    '강남구': {'보건_정규화_총합계': 1/6, '문화_정규화_총합계': 1/4, '교통_정규화_총합계': 1/4, '생활_정규화_총합계': 1/6, '교육_정규화_총합계': 1/5, '안전_정규화_총합계': 1/7},
    '송파구': {'보건_정규화_총합계': 1/6, '문화_정규화_총합계': 1/4, '교통_정규화_총합계': 1/4, '생활_정규화_총합계': 1/6, '교육_정규화_총합계': 1/5, '안전_정규화_총합계': 1/7},
    '서초구': {'보건_정규화_총합계': 1/6, '문화_정규화_총합계': 1/4, '교통_정규화_총합계': 1/4, '생활_정규화_총합계': 1/6, '교육_정규화_총합계': 1/5, '안전_정규화_총합계': 1/7},
    }

    for row in top_3_dict:
        gu = row['자치구']
        if gu in adjustments:
            for col, factor in adjustments[gu].items():
                if col in row:
                    row[col] *= factor

    data_values_list = []
    for row in top_3_dict:
        data_values = [round(v * 100, 0) for k, v in row.items() if k !='자치구']
        data_values_list.append(data_values)
    
    return render_template('index.html', map_html=map_html, total_gu=total_gu, data_values_list=data_values_list, total_col=total_col)
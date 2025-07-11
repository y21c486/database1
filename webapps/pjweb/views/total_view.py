from flask import Blueprint
from flask import render_template, redirect, url_for
from flask import request

import os
from pathlib import Path
import math

import pandas as pd

from ..db import data_util

total_bp = Blueprint('total', __name__, url_prefix="/total")

@total_bp.route('/total-from-db', methods=['GET'])
def total_from_db():
    rows = data_util.select_total()
    df_total = pd.DataFrame(rows, columns=['자치구', '보건_순위', '문화_순위', '교통_순위', '생활_순위', '교육_순위', '안전_순위', '자치구_순위'])
    df = df_total.values.tolist()

    return render_template('data/total.html', df=df, df_total=df_total)


@total_bp.route("/total-chart", methods=['GET']) # URL 경로 수정
def total_chart():
    # 파일 경로를 더 안정적으로 찾기 (앱의 루트 폴더 기준)
    # create_app이 있는 파일의 위치를 기준으로 경로를 잡는 것이 더 안정적

    bp_path = total_bp.root_path
    root_path = Path(bp_path).parent
    file_path = os.path.join(root_path, 'data_files', 'total_nor.csv')
    
    # 파일이 실제로 존재하는지 확인
    if not os.path.exists(file_path):
        return "오류: 데이터 파일을 찾을 수 없습니다.", 404

    total_chart_df = pd.read_csv(file_path)

    total_gu = total_chart_df['자치구'].tolist()
    total_col = total_chart_df.columns[1:7].str.replace("_정규화_총합계","").tolist()
    total_dict_list = total_chart_df.iloc[:, 0:7].to_dict(orient='records')

    selected_gu = request.args.get('gu', '강남구')

    total_list = None
    for row in total_dict_list:
        if row['자치구'] == selected_gu:
            total_list = row
            break
    
    data_values = [] # 기본값을 빈 리스트로 설정
    if total_list: # None이 아닐 때만 실행하도록 수정
        data_values = [v * 100 for k, v in total_list.items() if k != '자치구']
    

    return render_template('data/total_chart.html', total_gu=total_gu, data_values=data_values, total_col=total_col, selected_gu=selected_gu)


@total_bp.route("total-bar-chart", methods=['GET'])
def total_bar_chart():

    bp_path = total_bp.root_path
    root_path = Path(bp_path).parent
    file_path = os.path.join(root_path, 'data_files', 'total_nor.csv')
    total_bar_df = pd.read_csv(file_path)

    total_gu = total_bar_df['자치구'].tolist()
    total_mask = total_bar_df['자치구'] == total_gu
    total_data = (total_bar_df[total_mask]['자치구_정규화_총합계'] * 10).tolist()
    

    return render_template('data/total_bar_chart.html', total_gu=total_gu, total_data=total_data)

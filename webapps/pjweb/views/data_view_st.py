from flask import Blueprint
from flask import render_template, redirect, url_for
from flask import request

import os
from pathlib import Path
import math

import pandas as pd

from ..db import data_util

data_st_bp = Blueprint('stzoo', __name__, url_prefix="/data")

@data_st_bp.route('education-from-db', methods=['GET'])
def education_from_db():
    rows1 = data_util.select_education()
    df_education1 = pd.DataFrame(rows1, columns=['자치구', '방과후시설_순위', '초등학교밀도_순위', '유치원밀도_순위', '어린이밀도_순위', '학원수_순위', '순위_총합', '평균_순위', '최종_종합순위'])
    col1 = df_education1.columns
    df1 = df_education1.values.tolist()

    rows2 = data_util.select_facilities()
    df_facilities2 = pd.DataFrame(rows2, columns=['자치구', '방과후시설수', '순위', '정규화_방과후시설수'])
    col2 = df_facilities2.columns
    df2 = df_facilities2.values.tolist()

    rows3 = data_util.select_kindergarten_density()
    df_kindergarten_density3 = pd.DataFrame(rows3, columns=['자치구', '유치원밀도', '순위', '정규화_유치원밀도'])
    col3 = df_kindergarten_density3.columns
    df3 = df_kindergarten_density3.values.tolist()

    rows4 = data_util.select_Elementary_school_density()
    df_elementary_school_density_density4 = pd.DataFrame(rows4, columns=['자치구', '도시지역_면적', '초등학교수', '학급당_학생수', '학교당_학생수', '초등학교밀도', '순위', '정규화_초등학교밀도'])
    col4 = df_elementary_school_density_density4.columns
    df4 = df_elementary_school_density_density4.values.tolist()

    rows5 = data_util.select_Daycare_center_density()
    df_Daycare_center_density5 = pd.DataFrame(rows5, columns=['자치구', '어린이집밀도', '순위', '정규화_어린이집밀도'])
    col5 = df_Daycare_center_density5.columns
    df5 = df_Daycare_center_density5.values.tolist()

    rows6 = data_util.select_academies()
    df_academies_density6 = pd.DataFrame(rows6, columns=['자치구', '학원수', '순위', '정규화_학원수'])
    col6 = df_academies_density6.columns
    df6 = df_academies_density6.values.tolist()



    return render_template('data/education.html', col=[col1,col2,col3,col4,col5,col6], df=[df1,df2,df3,df4,df5,df6])




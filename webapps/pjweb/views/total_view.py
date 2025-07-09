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
    print(df)

    return render_template('data/total.html', df=df, df_total=df_total)





import pymysql

# 도헌 select 급해서 맨위에 올렸습니다. 욕해도 괜찮습니다.

def select_transportation():
    rows = None
    cursor = None
    conn = None
    try:
        conn = pymysql.connect(host="192.168.0.158", 
                               database='database1', 
                               user='project1', 
                               password='project1')
        
        cursor = conn.cursor()

        sql = "select * from transportation order by Transportation_rank"
        cursor.execute(sql)
        rows = cursor.fetchall()
    except Exception as e:
        print('데이터 조회 실패', e)
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

    return rows

def select_transportion():
    rows = None
    cursor = None
    conn = None
    try:
        conn = pymysql.connect(host="192.168.0.158", 
                               database='database1', 
                               user='project1', 
                               password='project1')
        
        cursor = conn.cursor()

        sql = "select * from transportation order by Transportation_rank"
        cursor.execute(sql)
        rows = cursor.fetchall()
    except Exception as e:
        print('데이터 조회 실패', e)
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

    return rows

def select_bicycle():
    rows = None
    cursor = None
    conn = None
    try:
        conn = pymysql.connect(host="192.168.0.158", 
                               database='database1', 
                               user='project1', 
                               password='project1')
        
        cursor = conn.cursor()

        sql = "select * from bicycle order by bicycle_rank"
        cursor.execute(sql)
        rows = cursor.fetchall()
    except Exception as e:
        print('데이터 조회 실패', e)
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

    return rows

def select_bus():
    rows = None
    cursor = None
    conn = None
    try:
        conn = pymysql.connect(host="192.168.0.158", 
                               database='database1', 
                               user='project1', 
                               password='project1')
        
        cursor = conn.cursor()

        sql = "select * from bus order by bus_rank"
        cursor.execute(sql)
        rows = cursor.fetchall()
    except Exception as e:
        print('데이터 조회 실패', e)
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

    return rows

def select_metro():
    rows = None
    cursor = None
    conn = None
    try:
        conn = pymysql.connect(host="192.168.0.158", 
                               database='database1', 
                               user='project1', 
                               password='project1')
        
        cursor = conn.cursor()

        sql = "select * from metro order by metro_rank"
        cursor.execute(sql)
        rows = cursor.fetchall()
    except Exception as e:
        print('데이터 조회 실패', e)
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

    return rows

def select_traffic():
    rows = None
    cursor = None
    conn = None
    try:
        conn = pymysql.connect(host="192.168.0.158", 
                               database='database1', 
                               user='project1', 
                               password='project1')
        
        cursor = conn.cursor()

        sql = "select * from traffic order by traffic_rank"
        cursor.execute(sql)
        rows = cursor.fetchall()
    except Exception as e:
        print('데이터 조회 실패', e)
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

    return rows


def select_total():
    rows = None
    cursor = None
    conn = None
    try:
        conn = pymysql.connect(host="192.168.0.158", 
                               database='database1', 
                               user='project1', 
                               password='project1')
        
        cursor = conn.cursor()

        sql = "select * from total_rank order by autonomous_district"
        cursor.execute(sql)
        rows = cursor.fetchall()
    except Exception as e:
        print('데이터 조회 실패', e)
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

    return rows


def select_health():
    rows = None
    cursor = None
    conn = None
    try:
        conn = pymysql.connect(host="192.168.0.158", 
                               database='database1', 
                               user='project1', 
                               password='project1')
        
        cursor = conn.cursor()

        sql = "select * from health_rank order by health_rank"
        cursor.execute(sql)
        rows = cursor.fetchall()
    except Exception as e:
        print('데이터 조회 실패', e)
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

    return rows


def select_pedia():
    rows = None
    cursor = None
    conn = None
    try:
        conn = pymysql.connect(host="192.168.0.158", 
                               database='database1', 
                               user='project1', 
                               password='project1')
        
        cursor = conn.cursor()

        sql = "select * from pedia order by pedia_rank"
        cursor.execute(sql)
        rows = cursor.fetchall()
    except Exception as e:
        print('데이터 조회 실패', e)
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

    return rows


def select_obstet():
    rows = None
    cursor = None
    conn = None
    try:
        conn = pymysql.connect(host="192.168.0.158", 
                               database='database1', 
                               user='project1', 
                               password='project1')
        
        cursor = conn.cursor()

        sql = "select * from obstet order by obstet_rank"
        cursor.execute(sql)
        rows = cursor.fetchall()
    except Exception as e:
        print('데이터 조회 실패', e)
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

    return rows


def select_center():
    rows = None
    cursor = None
    conn = None
    try:
        conn = pymysql.connect(host="192.168.0.158", 
                               database='database1', 
                               user='project1', 
                               password='project1')
        
        cursor = conn.cursor()

        sql = "select * from center order by center_rank"
        cursor.execute(sql)
        rows = cursor.fetchall()
    except Exception as e:
        print('데이터 조회 실패', e)
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

    return rows


def select_mental():
    rows = None
    cursor = None
    conn = None
    try:
        conn = pymysql.connect(host="192.168.0.158", 
                               database='database1', 
                               user='project1', 
                               password='project1')
        
        cursor = conn.cursor()

        sql = "select * from mental order by mental_rank"
        cursor.execute(sql)
        rows = cursor.fetchall()
    except Exception as e:
        print('데이터 조회 실패', e)
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

    return rows


def select_doctor():
    rows = None
    cursor = None
    conn = None
    try:
        conn = pymysql.connect(host="192.168.0.158", 
                               database='database1', 
                               user='project1', 
                               password='project1')
        
        cursor = conn.cursor()

        sql = "select * from doctor order by doctor_rank"
        cursor.execute(sql)
        rows = cursor.fetchall()
    except Exception as e:
        print('데이터 조회 실패', e)
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

    return rows


def select_unmet():
    rows = None
    cursor = None
    conn = None
    try:
        conn = pymysql.connect(host="192.168.0.158", 
                               database='database1', 
                               user='project1', 
                               password='project1')
        
        cursor = conn.cursor()

        sql = "select * from unmet order by unmet_rank"
        cursor.execute(sql)
        rows = cursor.fetchall()
    except Exception as e:
        print('데이터 조회 실패', e)
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

    return rows








def select_infra():
    rows = None
    cursor = None
    conn = None
    try:
        conn = pymysql.connect(host="192.168.0.158", 
                               database='database1', 
                               user='project1', 
                               password='project1')
        
        cursor = conn.cursor()

        sql = "select * from infra order by infra_rank"
        cursor.execute(sql)
        rows = cursor.fetchall()
    except Exception as e:
        print('데이터 조회 실패', e)
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

    return rows


def select_library():
    rows = None
    cursor = None
    conn = None
    try:
        conn = pymysql.connect(host="192.168.0.158", 
                               database='database1', 
                               user='project1', 
                               password='project1')
        
        cursor = conn.cursor()

        sql = "select * from library order by lib_rank"
        cursor.execute(sql)
        rows = cursor.fetchall()
    except Exception as e:
        print('데이터 조회 실패', e)
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

    return rows


def select_space():
    rows = None
    cursor = None
    conn = None
    try:
        conn = pymysql.connect(host="192.168.0.158", 
                               database='database1', 
                               user='project1', 
                               password='project1')
        
        cursor = conn.cursor()

        sql = "select * from space order by space_rank"
        cursor.execute(sql)
        rows = cursor.fetchall()
    except Exception as e:
        print('데이터 조회 실패', e)
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

    return rows


def select_sports():
    rows = None
    cursor = None
    conn = None
    try:
        conn = pymysql.connect(host="192.168.0.158", 
                               database='database1', 
                               user='project1', 
                               password='project1')
        
        cursor = conn.cursor()

        sql = "select * from sports order by sports_rank"
        cursor.execute(sql)
        rows = cursor.fetchall()
    except Exception as e:
        print('데이터 조회 실패', e)
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

    return rows


def select_culture_rank():
    rows = None
    cursor = None
    conn = None
    try:
        conn = pymysql.connect(host="192.168.0.158", 
                               database='database1', 
                               user='project1', 
                               password='project1')
        
        cursor = conn.cursor()

        sql = "select * from culture_rank order by culture_rank"
        cursor.execute(sql)
        rows = cursor.fetchall()
    except Exception as e:
        print('데이터 조회 실패', e)
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

    return rows

def select_education():
    rows = None
    cursor = None
    conn = None
    try:
        conn = pymysql.connect(host="192.168.0.158", 
                               database='database1', 
                               user='project1', 
                               password='project1')
        
        cursor = conn.cursor()

        sql = "select * from education order by Final_Overall_Ranking"
        cursor.execute(sql)
        rows = cursor.fetchall()
    except Exception as e:
        print('데이터 조회 실패', e)
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

    return rows

def select_facilities():
    rows = None
    cursor = None
    conn = None
    try:
        conn = pymysql.connect(host="192.168.0.158", 
                               database='database1', 
                               user='project1', 
                               password='project1')
        
        cursor = conn.cursor()

        sql = "select * from facilities order by Ranking"
        cursor.execute(sql)
        rows = cursor.fetchall()
    except Exception as e:
        print('데이터 조회 실패', e)
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

    return rows

def select_kindergarten_density():
    rows = None
    cursor = None
    conn = None
    try:
        conn = pymysql.connect(host="192.168.0.158", 
                               database='database1', 
                               user='project1', 
                               password='project1')
        
        cursor = conn.cursor()

        sql = "select * from kindergarten_density order by Ranking"
        cursor.execute(sql)
        rows = cursor.fetchall()
    except Exception as e:
        print('데이터 조회 실패', e)
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

    return rows

def select_Elementary_school_density():
    rows = None
    cursor = None
    conn = None
    try:
        conn = pymysql.connect(host="192.168.0.158", 
                               database='database1', 
                               user='project1', 
                               password='project1')
        
        cursor = conn.cursor()

        sql = "select * from Elementary_school_density order by ranking"
        cursor.execute(sql)
        rows = cursor.fetchall()
    except Exception as e:
        print('데이터 조회 실패', e)
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

    return rows

def select_Daycare_center_density():
    rows = None
    cursor = None
    conn = None
    try:
        conn = pymysql.connect(host="192.168.0.158", 
                               database='database1', 
                               user='project1', 
                               password='project1')
        
        cursor = conn.cursor()

        sql = "select * from Daycare_center_density order by ranking"
        cursor.execute(sql)
        rows = cursor.fetchall()
    except Exception as e:
        print('데이터 조회 실패', e)
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

    return rows

def select_academies():
    rows = None
    cursor = None
    conn = None
    try:
        conn = pymysql.connect(host="192.168.0.158", 
                               database='database1', 
                               user='project1', 
                               password='project1')
        
        cursor = conn.cursor()

        sql = "select * from academies order by ranking"
        cursor.execute(sql)
        rows = cursor.fetchall()
    except Exception as e:
        print('데이터 조회 실패', e)
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

    return rows



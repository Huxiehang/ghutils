import psycopg2
CONFIG={
"host":"localhost",
"port":"5432",
"database":'osm_rb',
"user":"postgres",
"password":"123456"}

def get_conn():
    return psycopg2.connect(**CONFIG)

def execute(sql):
    with psycopg2.connect(**CONFIG) as conn:
        with conn.cursor() as curs:
            curs.execute(sql)
            conn.commit()

def fetchall(sql):
    with psycopg2.connect(**CONFIG) as conn:
        with conn.cursor() as curs:
            curs.execute(sql)
            return curs.fetchall()
        
def fetchmany(sql,batch_size):
    with psycopg2.connect(**CONFIG) as conn:
        with conn.cursor(name='server_side_cursor') as curs:
            curs.execute(sql)
            rst=curs.fetchmany(batch_size)
            while rst:
                yield rst
                rst=curs.fetchmany(batch_size)

def fetchone(sql):
    with psycopg2.connect(**CONFIG) as conn:
        with conn.cursor() as curs:
            curs.execute(sql)
            rst=curs.fetchone()
            while rst:
                yield rst
                rst=curs.fetchone()

def construct_sql(city,bbox,key):
    x_min, y_min, x_max, y_max = bbox
    # hwk="trunk,motorway,primary,secondary,tertiary,residential".split(',')#[:-1]
    # hwk+=[k+'_link'for k in hwk]
    return f'''SELECT c.area_id,ST_ASEWKB(c.geom) 
    FROM ori_studies.elements r INNER JOIN
    ori_data.{city.lower().replace(' ','_')} c 
    ON r.area_id=c.area_id
    WHERE r.city='{city}' AND r.class='{key}' AND
    geom && box2d('BOX({x_min} {y_min}, {x_max} {y_max})'); '''

def fetch_geoms(city,bbox,key='building'):
    rst=fetchall(construct_sql(city,bbox,key))
    if len(rst)==0: return [],[]
    return map(list,zip(*rst))


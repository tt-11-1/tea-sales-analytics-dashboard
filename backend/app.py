"""霸王茶姬销量数据分析可视化平台 - Flask 后端。"""

import csv
import os
import sqlite3
from flask import Flask, jsonify, send_from_directory

app = Flask(__name__, static_folder="../frontend", static_url_path="")
DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "bawangchaji_sales.csv")
DB_PATH = os.path.join(os.path.dirname(__file__), "bawangchaji.db")
SQL_PATH = os.path.join(os.path.dirname(__file__), "..", "sql", "init.sql")


def connect_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """执行建表脚本，并把 CSV 写入 SQLite。"""
    conn = connect_db()
    with open(SQL_PATH, encoding="utf-8") as f:
        conn.executescript(f.read())
    conn.execute("DELETE FROM bawangchaji_sales")
    with open(DATA_PATH, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        values = [(
            row["日期"], row["城市"], row["门店编号"], row["产品名称"], row["产品类别"],
            float(row["单价(元)"]), int(row["销量(杯)"]), float(row["折扣"]),
            float(row["实付金额(元)"]), float(row["会员占比(%)"]), row["天气"],
            row["季节"], row["是否节假日"], row["营销活动"],
        ) for row in reader]
    conn.executemany("""
        INSERT INTO bawangchaji_sales
        (date,city,store_id,product,category,unit_price,quantity,discount,revenue,member_pct,weather,season,is_holiday,campaign)
        VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)
    """, values)
    conn.execute("DELETE FROM products")
    conn.execute("""INSERT INTO products(product,category,unit_price)
                    SELECT product,category,MAX(unit_price) FROM bawangchaji_sales GROUP BY product,category""")
    conn.execute("DELETE FROM cities")
    conn.execute("""INSERT INTO cities(city,store_count)
                    SELECT city,COUNT(DISTINCT store_id) FROM bawangchaji_sales GROUP BY city""")
    conn.commit()
    conn.close()


def query(sql):
    conn = connect_db()
    result = [dict(row) for row in conn.execute(sql).fetchall()]
    conn.close()
    return result


@app.route("/")
def index():
    return send_from_directory(app.static_folder, "index.html")


@app.get("/api/summary")
def summary():
    return jsonify(query("""SELECT SUM(quantity) total_qty, ROUND(SUM(revenue),2) total_revenue,
        COUNT(*) total_records, ROUND(AVG(member_pct),1) avg_member FROM bawangchaji_sales""")[0])


@app.get("/api/monthly")
def monthly():
    return jsonify(query("""SELECT printf('%04d-%02d',CAST(substr(date,1,4) AS INT),
        CAST(substr(date,6,instr(substr(date,6),'/')-1) AS INT)) month,
        SUM(quantity) qty, ROUND(SUM(revenue),2) revenue FROM bawangchaji_sales
        GROUP BY month ORDER BY month"""))


@app.get("/api/product_rank")
def product_rank():
    return jsonify(query("""SELECT product,SUM(quantity) qty,ROUND(SUM(revenue),2) revenue
        FROM bawangchaji_sales GROUP BY product ORDER BY qty DESC"""))


@app.get("/api/city_rank")
def city_rank():
    return jsonify(query("""SELECT city,SUM(quantity) qty,ROUND(SUM(revenue),2) revenue
        FROM bawangchaji_sales GROUP BY city ORDER BY revenue DESC"""))


@app.get("/api/season")
def season():
    return jsonify(query("""SELECT season,SUM(quantity) qty,ROUND(SUM(revenue),2) revenue
        FROM bawangchaji_sales GROUP BY season
        ORDER BY CASE season WHEN '春季' THEN 1 WHEN '夏季' THEN 2 WHEN '秋季' THEN 3 ELSE 4 END"""))


@app.get("/api/weather")
def weather():
    return jsonify(query("""SELECT weather,ROUND(AVG(quantity),1) avg_qty,ROUND(SUM(revenue),2) revenue
        FROM bawangchaji_sales GROUP BY weather ORDER BY avg_qty DESC"""))


@app.get("/api/campaign")
def campaign():
    return jsonify(query("""SELECT COALESCE(NULLIF(campaign,''),'无活动') campaign,
        SUM(quantity) qty,ROUND(SUM(revenue),2) revenue FROM bawangchaji_sales
        GROUP BY COALESCE(NULLIF(campaign,''),'无活动') ORDER BY revenue DESC"""))


@app.get("/api/discount")
def discount():
    return jsonify(query("""SELECT CASE WHEN discount=0 THEN '无折扣' WHEN discount<=0.10 THEN '九折'
        WHEN discount<=0.12 THEN '八八折' ELSE '八五折' END discount_level,
        SUM(quantity) qty,ROUND(SUM(revenue),2) revenue FROM bawangchaji_sales
        GROUP BY discount_level ORDER BY MIN(discount)"""))


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=8080, debug=True)

"""生成可由 GitHub Pages 直接托管的静态数据看板。"""

import json
import shutil
import sqlite3
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
DB = ROOT / "backend" / "bawangchaji.db"

QUERIES = {
    "summary": """SELECT SUM(quantity) total_qty, ROUND(SUM(revenue),2) total_revenue,
        COUNT(*) total_records, ROUND(AVG(member_pct),1) avg_member FROM bawangchaji_sales""",
    "monthly": """SELECT printf('%04d-%02d',CAST(substr(date,1,4) AS INT),
        CAST(substr(date,6,instr(substr(date,6),'/')-1) AS INT)) month,
        SUM(quantity) qty, ROUND(SUM(revenue),2) revenue FROM bawangchaji_sales
        GROUP BY month ORDER BY month""",
    "product_rank": """SELECT product,SUM(quantity) qty,ROUND(SUM(revenue),2) revenue
        FROM bawangchaji_sales GROUP BY product ORDER BY qty DESC""",
    "city_rank": """SELECT city,SUM(quantity) qty,ROUND(SUM(revenue),2) revenue
        FROM bawangchaji_sales GROUP BY city ORDER BY revenue DESC""",
    "season": """SELECT season,SUM(quantity) qty,ROUND(SUM(revenue),2) revenue
        FROM bawangchaji_sales GROUP BY season
        ORDER BY CASE season WHEN '春季' THEN 1 WHEN '夏季' THEN 2 WHEN '秋季' THEN 3 ELSE 4 END""",
    "weather": """SELECT weather,ROUND(AVG(quantity),1) avg_qty,ROUND(SUM(revenue),2) revenue
        FROM bawangchaji_sales GROUP BY weather ORDER BY avg_qty DESC""",
    "campaign": """SELECT COALESCE(NULLIF(campaign,''),'无活动') campaign,
        SUM(quantity) qty,ROUND(SUM(revenue),2) revenue FROM bawangchaji_sales
        GROUP BY COALESCE(NULLIF(campaign,''),'无活动') ORDER BY revenue DESC""",
    "discount": """SELECT CASE WHEN discount=0 THEN '无折扣' WHEN discount<=0.10 THEN '九折'
        WHEN discount<=0.12 THEN '八八折' ELSE '八五折' END discount_level,
        SUM(quantity) qty,ROUND(SUM(revenue),2) revenue FROM bawangchaji_sales
        GROUP BY discount_level ORDER BY MIN(discount)""",
}


def main():
    if not DB.exists():
        raise SystemExit("请先运行 python backend/app.py 生成数据库")

    (DOCS / "css").mkdir(parents=True, exist_ok=True)
    (DOCS / "js").mkdir(parents=True, exist_ok=True)
    (DOCS / "data").mkdir(parents=True, exist_ok=True)

    html = (ROOT / "frontend" / "index.html").read_text(encoding="utf-8")
    html = html.replace('href="/css/', 'href="./css/').replace('src="/js/', 'src="./js/')
    html = html.replace('<script src="./js/charts.js"></script>',
                        '<script>window.STATIC_MODE=true;</script>\n  <script src="./js/charts.js"></script>')
    (DOCS / "index.html").write_text(html, encoding="utf-8")
    shutil.copy2(ROOT / "frontend" / "css" / "style.css", DOCS / "css" / "style.css")
    shutil.copy2(ROOT / "frontend" / "js" / "charts.js", DOCS / "js" / "charts.js")
    (DOCS / ".nojekyll").touch()

    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    for name, sql in QUERIES.items():
        rows = [dict(row) for row in conn.execute(sql).fetchall()]
        payload = rows[0] if name == "summary" else rows
        (DOCS / "data" / f"{name}.json").write_text(
            json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8"
        )
    conn.close()
    print(f"已生成 GitHub Pages 版本: {DOCS}")


if __name__ == "__main__":
    main()

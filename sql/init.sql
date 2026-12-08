-- 霸王茶姬销量数据分析 - SQLite 初始化脚本
CREATE TABLE IF NOT EXISTS bawangchaji_sales (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date DATE NOT NULL, city VARCHAR(20) NOT NULL, store_id VARCHAR(10) NOT NULL,
    product VARCHAR(30) NOT NULL, category VARCHAR(20) NOT NULL,
    unit_price DECIMAL(10,2) NOT NULL, quantity INT NOT NULL,
    discount DECIMAL(3,2) DEFAULT 0, revenue DECIMAL(10,2) NOT NULL,
    member_pct DECIMAL(5,2), weather VARCHAR(10), season VARCHAR(10) NOT NULL,
    is_holiday VARCHAR(5) DEFAULT '否', campaign VARCHAR(30)
);
CREATE TABLE IF NOT EXISTS products (
    product_id INTEGER PRIMARY KEY AUTOINCREMENT,
    product VARCHAR(30) NOT NULL, category VARCHAR(20) NOT NULL,
    unit_price DECIMAL(10,2) NOT NULL, UNIQUE(product, category)
);
CREATE TABLE IF NOT EXISTS cities (
    city_id INTEGER PRIMARY KEY AUTOINCREMENT,
    city VARCHAR(20) NOT NULL UNIQUE, store_count INT DEFAULT 0
);
CREATE INDEX IF NOT EXISTS idx_sales_date ON bawangchaji_sales(date);
CREATE INDEX IF NOT EXISTS idx_sales_city ON bawangchaji_sales(city);
CREATE INDEX IF NOT EXISTS idx_sales_product ON bawangchaji_sales(product);
CREATE INDEX IF NOT EXISTS idx_sales_season ON bawangchaji_sales(season);

-- 以下查询可单独复制到 SQLite 客户端练习
-- 1. 各产品总销量排名
SELECT product, SUM(quantity) total_quantity, ROUND(SUM(revenue),2) total_revenue
FROM bawangchaji_sales GROUP BY product ORDER BY total_quantity DESC;
-- 2. 各城市销售额排名
SELECT city, ROUND(SUM(revenue),2) total_revenue
FROM bawangchaji_sales GROUP BY city ORDER BY total_revenue DESC;
-- 3. 各季节销量与销售额
SELECT season, SUM(quantity) total_quantity, ROUND(SUM(revenue),2) total_revenue
FROM bawangchaji_sales GROUP BY season;
-- 4. 天气条件下的平均销量
SELECT weather, ROUND(AVG(quantity),1) avg_quantity
FROM bawangchaji_sales GROUP BY weather ORDER BY avg_quantity DESC;
-- 5. 营销活动效果
SELECT COALESCE(NULLIF(campaign,''),'无活动') campaign, SUM(quantity) total_quantity,
       ROUND(SUM(revenue),2) total_revenue
FROM bawangchaji_sales GROUP BY COALESCE(NULLIF(campaign,''),'无活动') ORDER BY total_revenue DESC;
-- 6. 节假日与非节假日对比
SELECT is_holiday, SUM(quantity) total_quantity, ROUND(SUM(revenue),2) total_revenue
FROM bawangchaji_sales GROUP BY is_holiday;
-- 7. 会员占比表现
SELECT product, ROUND(AVG(member_pct),1) avg_member_pct
FROM bawangchaji_sales GROUP BY product ORDER BY avg_member_pct DESC;
-- 8. 不同折扣等级表现
SELECT CASE WHEN discount=0 THEN '无折扣' WHEN discount<=0.10 THEN '九折'
            WHEN discount<=0.12 THEN '八八折' ELSE '八五折' END discount_level,
       SUM(quantity) total_quantity, ROUND(SUM(revenue),2) total_revenue
FROM bawangchaji_sales GROUP BY discount_level ORDER BY MIN(discount);

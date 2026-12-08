# 霸王茶姬数据分析项目教程

## 1. 项目结构

```text
bawangchaji-viz/
├── backend/
│   └── app.py                  Flask 服务与数据接口
├── data/
│   └── bawangchaji_sales.csv  原始销售数据
├── frontend/
│   ├── index.html             页面结构
│   ├── css/style.css          页面样式
│   └── js/charts.js           ECharts 图表配置
├── sql/
│   └── init.sql               建表、索引与分析 SQL
├── requirements.txt
└── TUTORIAL.md
```

数据流是：`CSV → SQLite → Flask API → ECharts`。

## 2. 启动项目

在终端进入项目目录：

```bash
cd /Users/tt/Documents/ChatGPT/霸王茶姬数据分析与可视化/bawangchaji-viz
```

创建并启用独立 Python 环境：

```bash
python3 -m venv .venv
source .venv/bin/activate
```

安装依赖并启动：

```bash
pip install -r requirements.txt
python backend/app.py
```

打开 `http://127.0.0.1:8080`。程序启动时会重新读取 CSV，并生成 SQLite 数据库 `backend/bawangchaji.db`。

## 3. 理解后端

`init_db()` 完成三件事：

1. 执行 `sql/init.sql` 建表和索引。
2. 清空销售表，防止重复导入。
3. 读取中文 CSV 表头，将每一行转换为数据库字段。

例如 CSV 的 `销量(杯)` 对应数据库的 `quantity`，`实付金额(元)` 对应 `revenue`。

接口中的 SQL 使用 `SUM`、`AVG`、`COUNT` 和 `GROUP BY` 完成聚合。例如：

```sql
SELECT product, SUM(quantity) AS qty
FROM bawangchaji_sales
GROUP BY product
ORDER BY qty DESC;
```

这段 SQL 的执行顺序可以理解为：读取销售表 → 按产品分组 → 汇总销量 → 从高到低排序。

## 4. 查看和验证接口

浏览器可直接打开：

- `http://127.0.0.1:8080/api/summary`
- `http://127.0.0.1:8080/api/monthly`
- `http://127.0.0.1:8080/api/product_rank`
- `http://127.0.0.1:8080/api/city_rank`
- `http://127.0.0.1:8080/api/season`
- `http://127.0.0.1:8080/api/weather`
- `http://127.0.0.1:8080/api/campaign`
- `http://127.0.0.1:8080/api/discount`

接口返回 JSON。`frontend/js/charts.js` 使用 `fetch()` 获取这些数据，再交给 ECharts 绘图。

## 5. 理解前端图表

HTML 负责准备图表容器：

```html
<div id="chart-product" class="chart-box"></div>
```

JavaScript 找到容器并初始化图表：

```javascript
const c = echarts.init(document.getElementById("chart-product"));
c.setOption({ /* 坐标轴、数据和样式 */ });
```

其中 `xAxis`、`yAxis` 定义坐标轴，`series` 决定图表类型和数据。窗口尺寸变化时调用 `resize()`，图表便能适配屏幕。

## 6. 继续练习

建议按下面顺序扩展：

1. 在 SQL 中增加“节假日与非节假日平均销量”查询。
2. 在 Flask 中新增 `/api/holiday` 接口。
3. 在 HTML 中增加 `chart-holiday` 容器。
4. 在 JavaScript 中用柱状图展示接口结果。
5. 加入城市或产品筛选参数，并用带参数的 SQL 查询返回结果。

每次扩展都沿用同一条链路：先写 SQL，再封装 API，最后画图。

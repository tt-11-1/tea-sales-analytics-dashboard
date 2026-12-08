# 茶饮销售数据分析与可视化

> 一个从表格截图整理、SQL 分析到可视化看板的完整学习项目。

![项目看板](screenshots/dashboard.png)

## 项目概述

本项目对 300 条模拟茶饮销售记录进行整理、查询和可视化，回答以下问题：

- 不同城市和产品的销量、销售额表现如何？
- 月度销量和销售额如何变化？
- 季节、天气、折扣及营销活动下的样本表现有何差异？

**数据说明：** 数据由学习材料中的电子表格截图整理重建，仅用于学习和作品展示，不代表品牌真实经营数据。

## 在线演示

[点击查看在线数据看板](https://tt-11-1.github.io/tea-sales-analytics-dashboard/)

## 工作流程

```text
电子表格截图
      ↓
字段识别与重叠行校对
      ↓
CSV / XLSX 结构化数据
      ↓
SQLite 建表与 SQL 聚合
      ↓
Flask API 返回分析结果
      ↓
ECharts 数据看板
```

## 看板指标

- 总销量、总销售额、记录数与平均会员占比
- 月度销量与销售额趋势
- 产品销量和城市销售额排名
- 季节、天气、营销活动与折扣表现

## 技术与工具

| 环节 | 工具 |
| --- | --- |
| 数据整理 | Excel / CSV |
| 数据存储与查询 | SQLite / SQL |
| 后端接口 | Python / Flask |
| 可视化 | ECharts / HTML / CSS / JavaScript |
| 代码与展示 | Git / GitHub Pages |

## 项目结构

```text
bawangchaji-viz/
├── backend/          # Flask API 与 SQLite 数据库
├── data/             # CSV、XLSX 及数据重建说明
├── docs/             # GitHub Pages 静态演示版
├── frontend/         # 看板页面与 ECharts 图表
├── scripts/          # 静态数据生成脚本
├── sql/init.sql      # 建表与示例分析脚本
├── AI_COLLABORATION.md
└── TUTORIAL.md
```

## 本地运行

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python backend/app.py
```

打开 `http://127.0.0.1:8080`。启动时会根据 CSV 重建本地 SQLite 数据库。

## 生成 GitHub Pages 版本

```bash
python scripts/build_static.py
python -m http.server 8000 --directory docs
```

打开 `http://127.0.0.1:8000`预览。GitHub 仓库中将 Pages 发布目录设置为 `main /docs`即可上线。

## AI 协作与个人贡献

项目采用 AI 辅助方式完成。我负责项目问题定义、原始材料提供、数据校对、分析指标确认、运行验证和结果解读；AI 辅助代码搭建、调试、解释与文档整理。

查看完整说明：[AI_COLLABORATION.md](AI_COLLABORATION.md)

## 项目局限

- 数据为学习用模拟数据，样本数量和时间节点有限。
- 数据中缺少门店规模、客流量、营销投入与曝光量等变量。
- 项目结果用于描述样本现象，不用于证明营销活动与销量之间的因果关系。

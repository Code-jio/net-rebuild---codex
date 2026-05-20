# 成员单位手册 2.0 原型

这是“高端装备制造联合实验室成员单位手册”的 Vue + Vite 前端原型，当前阶段定位为信息展示，不包含新闻资讯、业务申请、活动发布等门户功能。

## 本地运行

```bash
npm install
npm run dev -- --port 5173
```

访问 `http://127.0.0.1:5173/`。

## 构建

```bash
npm run build
```

## 数据来源

原始资料位于 `resource/`：

- `成员单位通讯录20260512(1).docx`
- `专家委员会名单—2025.11.28更新.xlsx`
- `高端装备制造联合实验室简介.pdf`

结构化数据位于 `data/`：

- `members.json`：成员单位展示数据，联系方式默认隐藏。
- `experts.json`：战略咨询委员会专家数据，缺失字段以“待补充”方式展示。
- `structured_summary.json`：成员单位、专家、分类数量摘要。

资源提取脚本位于 `scripts/`。如原始资料更新，可先运行资源提取脚本，再运行结构化数据脚本。

```bash
python scripts/extract_resources.py
python scripts/build_structured_data.py
```

## 内容校准说明

成员单位关键词来自现有资料的初步提炼，适合用于方案讨论和初版展示。正式上线前建议交由甲方或成员单位确认；当前版本不做“成员单位与产业服务方向”的强绑定筛选。

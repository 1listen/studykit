# 学习工具箱 StudyKit

一个用 [Streamlit](https://streamlit.io) 构建的轻量学习工具集，部署于 Streamlit Community Cloud。

## 功能

| 模块 | 说明 |
| --- | --- |
| 🔐 摩斯密码 | 文字与摩斯电码双向转换，支持字母、数字与常用标点 |
| 📊 文本统计 | 字符/词数/唯一词统计，高频词 TOP10 图表与 CSV 导出 |
| 🎯 综测计算 | 按学分加权计算平均分与 4.0 制 GPA |
| 📐 单位换算 | 长度、重量、温度、数据存储四类单位换算 |

## 本地运行

```bash
pip install -r requirements.txt
streamlit run app.py
```

浏览器打开 http://localhost:8501 即可。

## 部署

1. 将本目录推送到 GitHub 仓库；
2. 打开 https://share.streamlit.io ，用 GitHub 账号登录；
3. New app → 选择该仓库、分支 `main`、主文件 `app.py` → Deploy。

构建完成后会得到一个 `https://<app-name>.streamlit.app` 的公开域名。

## 说明

所有计算都在浏览器会话内完成，不上传、不留存任何用户数据。

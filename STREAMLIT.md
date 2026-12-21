# 催化文献工作台 · 教学版

应用直接使用本仓库 docs/index.html。演示数据为模拟记录。页面可预览本地 PDF、填写记录、检查单位和来源、批量导入及导出 CSV。只在当前浏览器页面处理文件，刷新前请导出 CSV。重新导入时需要再次复核。无需任何密钥。本版不提供多人共享数据库、模型训练或 DFT 计算。

## 在 Streamlit Community Cloud 启动

登录 https://share.streamlit.io/ 后选择 Create app → Yup, I have an app. → Paste GitHub URL，粘贴 https://github.com/yuanqin111/catalyst-literature/blob/streamlit-classroom/streamlit_app.py 。也可手动填写下表，Advanced settings 中选择 Python 3.12，Secrets 留空，点击 Deploy。

| 项目 | 填入内容 |
|---|---|
| Repository | yuanqin111/catalyst-literature |
| Branch | streamlit-classroom |
| Main file path | streamlit_app.py |

部署后用未登录的浏览器打开生成的链接，测试两条示例的换算和导出。若无法启动，打开 Manage app 查看日志并核对分支与依赖版本。

## 本地使用

在项目目录用 Python 3.12 运行以下命令。

```
python -m pip install -r requirements.txt
python -m streamlit run streamlit_app.py
```

断网时也可以直接双击 docs/index.html。

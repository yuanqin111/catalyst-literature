"""Streamlit entry point for the self-contained public teaching page."""
from pathlib import Path
import streamlit as st

PAGE = Path(__file__).resolve().parent / "docs" / "index.html"
st.set_page_config(page_title="催化文献工作台 · 教学版", page_icon="⚗️", layout="wide",
                   initial_sidebar_state="collapsed")
st.iframe(PAGE, height="content", alt="催化文献数据核对、单位换算与 CSV 导出")
st.caption("练习记录只在当前页面保留。刷新或离开前，请先导出 CSV。")
st.download_button("下载离线教学页", data=PAGE.read_bytes(), file_name="catalyst-literature.html",
                   mime="text/html", on_click="ignore")

import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(
    page_title="کاوشگر نظام مسائل و شبیه‌ساز مالیاتی ایران",
    page_icon="📊",
    layout="wide",
)

# ---------------------------------------------------------------------------
# استایل: راست‌چین کردن صفحه و رنگ‌بندی هماهنگ با نسخه‌ی HTML
# ---------------------------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Vazirmatn:wght@400;500;600;700;800&family=IBM+Plex+Mono:wght@400;600&display=swap');

    html, body, [class*="css"] {
        direction: rtl;
        font-family: 'Vazirmatn', sans-serif;
    }
    .stTabs [data-baseweb="tab-list"] { direction: rtl; gap: 6px; }
    .stTabs [data-baseweb="tab"] { font-weight: 600; font-size: 15px; }

    .branch-card {
        background: #F1ECE0;
        border-radius: 12px;
        padding: 18px 18px 14px;
        border-top: 4px solid #DED5C0;
        min-height: 220px;
    }
    .branch-card.structural { border-top-color: #B5563A; }
    .branch-card.admin      { border-top-color: #33698A; }
    .branch-card.behavioral { border-top-color: #5B7A56; }

    .branch-title {
        font-weight: 700;
        font-size: 15px;
        margin-bottom: 10px;
    }
    .branch-card ul { list-style: none; margin: 0; padding: 0; }
    .branch-card li {
        font-size: 14px;
        line-height: 1.9;
        padding: 8px 12px;
        background: #FBF8F2;
        border-radius: 8px;
        margin-bottom: 7px;
        border-right: 3px solid #DED5C0;
    }

    div[data-testid="stMetric"] {
        background: #F1ECE0;
        border-radius: 12px;
        padding: 14px 16px;
    }
    div[data-testid="stMetricLabel"] {
        font-family: 'IBM Plex Mono', monospace;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("📊 کاوشگر نظام مسائل و شبیه‌ساز مالیاتی ایران")

tab1, tab2 = st.tabs(["🔍 کاوشگر نظام مسائل", "⚙️ شبیه‌ساز خط‌مشی"])

# ---------------------------------------------------------------------------
# تب ۱: درخت نظام مسائل
# ---------------------------------------------------------------------------
with tab1:
    st.header("درخت نظام مسائل مالیاتی (استخراج شده از ۳۰ مقاله)")
    st.caption("سه ریشه‌ی اصلی چالش‌های نظام مالیاتی، استخراج‌شده از ادبیات پژوهشی")

    branches = {
        "structural": {
            "title": "ساختاری/اقتصادی",
            "items": ["فقدان PIT", "معافیت‌های غیرهدفمند", "تورم ساختاری"],
        },
        "admin": {
            "title": "اداری/فناوری",
            "items": ["چالش سامانه مودیان", "شرکت‌های صوری", "ممیزی سنتی"],
        },
        "behavioral": {
            "title": "رفتاری/اخلاقی",
            "items": ["ادراک بی‌عدالتی", "ضعف سرمایه اجتماعی", "هزینه‌های تمکین"],
        },
    }

    col1, col2, col3 = st.columns(3)
    for col, key in zip((col1, col2, col3), branches.keys()):
        branch = branches[key]
        items_html = "".join(f"<li>{item}</li>" for item in branch["items"])
        with col:
            st.markdown(
                f"""
                <div class="branch-card {key}">
                    <div class="branch-title">{branch['title']}</div>
                    <ul>{items_html}</ul>
                </div>
                """,
                unsafe_allow_html=True,
            )

# ---------------------------------------------------------------------------
# تب ۲: شبیه‌ساز اثرگذاری سیاست‌ها
# ---------------------------------------------------------------------------
with tab2:
    st.header("شبیه‌ساز اثرگذاری سیاست‌ها")
    st.caption("میزان هر سیاست را تنظیم کن تا اثر آن بر شاخص‌های کلیدی را ببینی")

    c1, c2 = st.columns([1, 1])

    with c1:
        s1 = st.slider("استقرار سامانه مودیان و هوش مصنوعی (%)", 0, 100, 40)
        s2 = st.slider("اصلاح نرخ مالیات بر مجموع درآمد (PIT) (%)", 0, 100, 20)
        s3 = st.slider("ثبات قوانین و کاهش تورم (%)", 0, 100, 25)
        s4 = st.slider("افزایش شفافیت و سرمایه اجتماعی (%)", 0, 100, 30)

    # مدل محاسباتی ساده (نمایشی)
    tax_gap_reduction = (s1 * 0.4 + s2 * 0.2 + s3 * 0.2 + s4 * 0.2) / 10
    gdp_ratio = 7.5 + (tax_gap_reduction * 0.8)
    compliance_idx = 40 + (s1 * 0.3 + s4 * 0.5)

    with c2:
        st.metric("کاهش شکاف مالیاتی", f"{tax_gap_reduction:.1f}%")
        st.metric("نسبت مالیات به GDP", f"{gdp_ratio:.1f}%")
        st.metric("شاخص تمکین داوطلبانه", f"{compliance_idx:.0f}/100")
        # نکته: compliance_idx می‌تواند از ۱۰۰ عبور کند (حداکثر ۱۲۰)،
        # بنابراین برای نوار پیشرفت مقدار را بین ۰ و ۱ محدود می‌کنیم.
        st.progress(min(max(compliance_idx / 100, 0.0), 1.0))

    st.caption("این یک مدل محاسباتی ساده و نمایشی است و صرفاً برای نشان‌دادن جهت اثرگذاری سیاست‌ها طراحی شده، نه پیش‌بینی دقیق اقتصادی.")

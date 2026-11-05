"""Қолданбаның ортақ көрінісі. CSS ішінде пайдаланушы деректері жоқ."""

import streamlit as st


def apply_style():
    st.html("""<style>
    .stMainBlockContainer {padding-top:2rem; padding-bottom:3rem; max-width:1440px;}
    [data-testid="stSidebar"] {border-right:1px solid #e9e5f2;}
    [data-testid="stSidebarUserContent"] {padding-top:2rem;}
    [data-testid="stSidebar"] h1 {font-size:1.45rem; letter-spacing:-.04em;}
    [data-testid="stSidebar"] [data-testid="stRadio"] label {
      padding:.6rem .75rem; border-radius:10px; margin:3px 0;
      transition:background .15s;}
    [data-testid="stSidebar"] [data-testid="stRadio"] label:hover {background:#eee9fa;}
    [data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) {
      background:#e9e0fc; color:#512da8; font-weight:650;}
    .fund-hero {position:relative; isolation:isolate; display:flex; align-items:center;
      justify-content:space-between; gap:24px; overflow:hidden; box-sizing:border-box;
      background:linear-gradient(115deg,#35215a,#624092); border:1px solid #75549e;
      border-radius:24px; padding:30px 34px; margin:0 0 10px;
      box-shadow:0 12px 30px #45276b18;}
    .fund-hero::after {content:""; position:absolute; width:320px; height:320px;
      border:1px solid #ffffff15; border-radius:50%; right:-70px; top:-190px; z-index:-1;}
    .fund-hero .eyebrow {font-size:11px; letter-spacing:.13em; color:#e4d7fc; font-weight:650;}
    .fund-hero h1 {color:white; font-size:clamp(1.7rem,2.8vw,2.4rem); line-height:1.2;
      letter-spacing:-.035em; padding:0; margin:12px 0;}
    .fund-hero p {color:#eee6fb; font-size:14px; margin:0; line-height:1.6;}
    .fund-pills {display:flex; flex-wrap:wrap; gap:8px; margin-top:18px;}
    .fund-pills span {font-size:11px; color:#fff; padding:5px 11px; border:1px solid #ffffff30;
      background:#ffffff0c; border-radius:20px;}
    .fund-hero svg {width:190px; min-width:150px; height:160px; flex-shrink:0;}
    .st-key-filter_panel {background:white; border:1px solid #e7e0ef; border-radius:18px;
      padding:20px; box-shadow:0 4px 20px #3c245705;}
    .st-key-stat_tools [data-testid="stMetric"] {background:#f0eafa; border-color:#dfd2f1;}
    .st-key-stat_subjects [data-testid="stMetric"] {background:#eaf4f3; border-color:#d1e7e2;}
    .st-key-stat_subjects [data-testid="stMetricValue"] {color:#257566;}
    .st-key-stat_criteria [data-testid="stMetric"] {background:#fff3e6; border-color:#f3dfc5;}
    .st-key-stat_criteria [data-testid="stMetricValue"] {color:#9b6321;}
    [data-testid="stMetric"] {background:#fff; border:1px solid #e9e5f2;
      border-radius:14px; padding:.6rem 1rem; min-height:0; box-shadow:0 3px 12px #30214f05;}
    [data-testid="stMetricValue"] {font-weight:700; font-size:1.75rem; line-height:1.2; color:#51368b;}
    [data-testid="stMetricLabel"] {color:#706781; min-height:0; margin-bottom:.15rem;}
    [data-testid="stVerticalBlockBorderWrapper"] {border-color:#e9e5f2;}
    [data-testid="stForm"] {background:white; border-radius:16px;}
    h2, h3 {letter-spacing:-.025em;}
    .stButton button, .stDownloadButton button {font-weight:600;}
    button:focus-visible, input:focus-visible {outline:2px solid #8b5cf6; outline-offset:2px;}
    @media(max-width:700px) {
      .stMainBlockContainer {padding-top:1.2rem; padding-left:1rem; padding-right:1rem;}
      .fund-hero {padding:24px;}
      .fund-hero svg {display:none;}
    }
    </style>""")


def render_hero(title):
    from html import escape

    st.html(f"""<section class="fund-hero" aria-label="Жұмыс кеңістігі">
      <div><div class="eyebrow">КАФЕДРА ҚОРЫ · ОҚЫТУШЫ КЕҢІСТІГІ</div>
      <h1>{escape(title)}</h1>
      <p>Әр тапсырмаға — айқын талап.<br>Бағалау материалдарыңызды бір кеңістікте басқарыңыз.</p>
      <div class="fund-pills"><span>Пәндер мен материалдар</span><span>Бағалау критерийлері</span><span>Ортақ қор</span></div></div>
      <svg viewBox="0 0 220 180" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">
        <circle cx="118" cy="90" r="75" fill="#ffffff09"/>
        <rect x="51" y="30" width="100" height="132" rx="12" fill="#bfa5e8" transform="rotate(-12 100 90)"/>
        <rect x="72" y="17" width="105" height="140" rx="12" fill="#fff" transform="rotate(7 120 90)"/>
        <rect x="91" y="42" width="51" height="8" rx="4" fill="#7251a4"/>
        <path d="M94 72l4 4 8-9 M94 96l4 4 8-9 M94 120l4 4 8-9" stroke="#438c7d" stroke-width="3" fill="none" stroke-linecap="round"/>
        <path d="M118 72h31 M118 96h31 M118 120h22" stroke="#ddd3eb" stroke-width="6" stroke-linecap="round"/>
        <circle cx="171" cy="138" r="25" fill="#f3cc83"/>
        <path d="m160 138 8 8 14-16" fill="none" stroke="#60421e" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="m43 57 3-8 3 8 8 3-8 3-3 8-3-8-8-3z" fill="#eedcfa"/>
      </svg></section>""")

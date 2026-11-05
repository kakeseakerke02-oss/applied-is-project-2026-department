"""Бірыңғай визуалдық стиль: графит, ақ және көк акцент."""

from html import escape
import streamlit as st


def apply_style():
    st.html("""<style>
    .stMainBlockContainer {padding:4.8rem 2.5rem 3rem; max-width:1440px;}
    [data-testid="stSidebar"] {border-right:1px solid #e5e8ee; background:#fff;}
    [data-testid="stSidebarUserContent"] {padding:2.5rem 1.1rem 1.5rem;}
    .q-brand {display:flex; align-items:center; gap:12px; margin:0 0 8px;}
    .q-mark {position:relative; display:inline-block; width:42px; height:42px; flex:none;
      border-radius:12px; background:#2855e8; box-shadow:0 4px 12px #2855e820;}
    .q-mark::before,.q-mark::after {content:""; position:absolute; top:11px; width:10px;
      height:18px; border:2px solid white;}
    .q-mark::before {left:9px; border-radius:3px 0 0 5px; transform:skewY(10deg); border-right-width:1px;}
    .q-mark::after {right:9px; border-radius:0 3px 5px 0; transform:skewY(-10deg); border-left-width:1px;}
    .q-brand strong {display:block; color:#182131; font-size:19px; letter-spacing:-.5px;}
    .q-brand small {color:#46556b; font-size:11px; letter-spacing:1.5px;}
    [data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p {
      color:#46556b !important; opacity:1;}
    input::placeholder, textarea::placeholder {color:#59677b !important; opacity:1;}
    [data-testid="stSidebar"] [data-testid="stRadio"] label {
      padding:10px 12px; border-radius:9px; margin:2px 0; transition:background .15s;}
    [data-testid="stSidebar"] [data-testid="stRadio"] label:hover {background:#f3f5fa;}
    [data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) {
      background:#edf2ff; color:#234bce; font-weight:650; box-shadow:inset 3px 0 #2855e8;}
    .q-hero {display:grid; grid-template-columns:minmax(0,1fr) 260px; gap:40px;
      align-items:center; padding:8px 0 26px; margin-bottom:4px;}
    .q-eyebrow {display:flex; align-items:center; gap:8px; color:#59677d;
      font-size:11px; letter-spacing:1.4px; font-weight:650;}
    .q-eyebrow::before {content:""; width:6px; height:6px; background:#2855e8; border-radius:50%;}
    .q-hero h1 {color:#172130; font-size:clamp(2rem,3.4vw,3.15rem); line-height:1.12;
      letter-spacing:-1.7px; font-weight:740; margin:17px 0 16px; padding:0;}
    .q-hero h1 span {color:#2855e8;}
    .q-hero p {color:#46556b; font-size:14px; line-height:1.75; max-width:510px; margin:0;}
    .q-cover {position:relative; height:184px; box-sizing:border-box; overflow:hidden;
      background:#eaf0ff; color:#21409a; border:1px solid #cfdbfa; border-radius:18px; padding:23px;
      box-shadow:0 8px 22px #2855e80a;}
    .q-cover .q-mark {width:38px; height:38px; background:#2855e8; box-shadow:none;}
    .q-cover::after {content:""; position:absolute; width:150px; height:150px;
      border:1px solid #2855e817; border-radius:50%; right:-34px; top:18px;
      box-shadow:0 0 0 24px #2855e805,0 0 0 48px #2855e804;}
    .q-cover small {display:block; color:#3d5795; font-size:10px; letter-spacing:2px; margin:16px 0 5px;}
    .q-cover strong {font-size:18px; font-weight:550; letter-spacing:-.3px;}
    [data-testid="stMetric"] {background:#fff; border:1px solid #e3e7ed;
      border-radius:12px; padding:14px 20px; min-height:0; box-shadow:0 2px 4px #18233302;}
    [data-testid="stMetricValue"] {font-weight:650; font-size:1.9rem; line-height:1.15;
      letter-spacing:-1px; color:#1b2738;}
    [data-testid="stMetricLabel"], [data-testid="stMetricLabel"] p {
      color:#46556b; min-height:0; margin-bottom:5px; font-size:12px;}
    .st-key-filter_panel {background:#fff; border:1px solid #e3e7ed; border-radius:14px;
      padding:18px 20px; box-shadow:0 3px 12px #17213003;}
    [data-testid="stForm"] {background:#fff; border-radius:14px; border-color:#e3e7ed;}
    h2,h3 {letter-spacing:-.6px; color:#1c293b;}
    .stButton button,.stDownloadButton button {font-weight:550; border-radius:8px;}
    [data-testid="stDataFrame"] {border-radius:12px; overflow:hidden;}
    button:focus-visible,input:focus-visible {outline:2px solid #2855e8; outline-offset:2px;}
    @media(max-width:900px) {
      .q-hero {grid-template-columns:1fr; gap:0;} .q-cover {display:none;}
      .stMainBlockContainer {padding:4.8rem 1.2rem 2rem;}
    }
    </style>""")


def render_brand():
    st.html("""<div class="q-brand"><span class="q-mark" aria-hidden="true"></span>
      <div><strong>Кафедра қоры</strong><small>БАҒАЛАУ ОРТАСЫ</small></div></div>""")


def render_hero(title):
    heading = "Бағалау құралдары<br><span>бір кеңістікте.</span>" if title == "Бағалау құралдары қоры" else escape(title)
    st.html(f"""<section class="q-hero" aria-label="Кафедраның бағалау құралдары қоры">
      <div><div class="q-eyebrow">ОҚЫТУШЫНЫҢ ЖҰМЫС КЕҢІСТІГІ</div>
      <h1>{heading}</h1><p>Оқу материалдарын жинақтаңыз, бағалау талаптарын реттеңіз.<br>
      Қажетті тапсырмаңыз әрдайым қолыңызда.</p></div>
      <aside class="q-cover" aria-hidden="true"><span class="q-mark"></span>
      <small>КАФЕДРАНЫҢ ОРТАҚ ҚОРЫ</small><strong>Білім. Талап. Нәтиже.</strong></aside>
      </section>""")

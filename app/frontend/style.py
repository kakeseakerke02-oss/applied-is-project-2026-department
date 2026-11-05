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
    .st-key-page_hero {background:#30214f; border-radius:20px; padding:1.5rem 1.8rem;
      margin-bottom:.5rem; border-left:5px solid #bca2f8;}
    .st-key-page_hero h1 {color:#fff; font-size:2.15rem; letter-spacing:-.045em; padding:.2rem 0;}
    .st-key-page_hero [data-testid="stCaptionContainer"],
    .st-key-page_hero [data-testid="stCaptionContainer"] p {color:#f0eafa !important; opacity:1;}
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
      .st-key-page_hero {padding:1.1rem;}
      .st-key-page_hero h1 {font-size:1.6rem;}
    }
    </style>""")

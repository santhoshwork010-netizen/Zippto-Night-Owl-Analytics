"""Zippto Night Owl dashboard theme. Keep the logo in Dashboard/static."""
from base64 import b64encode
from pathlib import Path

import streamlit as st


def apply_dashboard_styles() -> None:
    logo = Path(__file__).parent / "static" / "night_owl_full.png"
    image = ""
    if logo.is_file():
        image = "data:image/png;base64," + b64encode(logo.read_bytes()).decode("ascii")

    css = """
    <style>
    .stApp {
        background-color: #090D18 !important;
        background-image:
            radial-gradient(ellipse at 8% 4%, rgba(91,91,214,.20), transparent 34%),
            radial-gradient(ellipse at 92% 12%, rgba(22,135,232,.15), transparent 32%),
            radial-gradient(ellipse at 82% 92%, rgba(21,155,119,.16), transparent 34%),
            radial-gradient(ellipse at 14% 84%, rgba(216,86,165,.08), transparent 32%);
        background-attachment: fixed;
        background-repeat: no-repeat;
        background-size: 118% 118%;
        color: #F4F7FB;
    }
    [data-testid="stHeader"] {background: #090D18 !important}
    .st-key-dashboard_surface {
        background:
            radial-gradient(ellipse at 8% 0%, rgba(83,104,232,.15), transparent 34%),
            radial-gradient(ellipse at 96% 18%, rgba(24,169,153,.13), transparent 32%),
            radial-gradient(ellipse at 22% 86%, rgba(216,86,165,.06), transparent 34%);
        border-radius: 1.25rem;
        padding: clamp(.75rem,2vw,1.5rem);
        color: #F4F7FB;
    }
    .st-key-dashboard_hero {
        background: radial-gradient(circle at 12% 18%,#ffffff25,transparent 32%),
                    linear-gradient(125deg,#293779,#4B4AA8 56%,#147E85);
        border: 1px solid #ffffff3d;
        border-radius: 1.35rem;
        margin-bottom: 1rem;
        padding: clamp(1.5rem,4vw,2.5rem) 1.35rem;
        text-align: center;
    }
    .st-key-dashboard_hero h1 {
        display: flex; align-items: center; justify-content: center;
        flex-wrap: wrap; gap: .8rem;
        font-size: clamp(1.7rem,4vw,2.8rem);
        font-weight: 800;
    }
    .st-key-dashboard_hero h1::after {
        content: ""; display: __DISPLAY__;
        background: #eef2fa __IMAGE__ center / contain no-repeat;
        width: 3.6rem; height: 4.5rem; border-radius: 1rem;
    }
    .st-key-dashboard_hero [data-testid="stHeadingIconWrapper"] {
        background: linear-gradient(145deg,#7154E8,#D04F9A 48%,#0D9294);
        border-radius: 1rem; display: inline-flex;
        align-items: center; justify-content: center; width: 3.2rem; height: 3.2rem;
    }
    .st-key-dashboard_surface :is(h1,h2,h3,h4,[data-testid="stWidgetLabel"],
        [data-testid="stMetricLabel"],[data-testid="stMetricValue"],
        [data-testid*="CardTitle"],[data-testid*="CardHeader"]) {
        color: #F4F7FB !important;
    }
    .st-key-dashboard_surface [data-testid="stCaptionContainer"],
    .st-key-dashboard_surface [data-testid*="CardCaption"] {color:#B5BDD0 !important}
    .st-key-dashboard_hero [data-testid="stCaptionContainer"] {color:#E5EDFF !important}
    .st-key-dashboard_surface [data-testid="stMetric"] {
        background: transparent !important;
        border: 1px solid #2A3448 !important;
        border-radius: 1rem;
    }
    .st-key-dashboard_surface :is([data-testid="stButtonGroup"],[data-testid="stButton"],
        [data-testid="stPopover"]) button {
        background: #0E1322 !important;
        color: #F4F7FB !important;
        border-color: #2A3448 !important;
        font-weight: 700;
    }
    .st-key-dashboard_surface [data-testid="stButtonGroup"] button {
        background: #090D18 !important;
    }
    .st-key-dashboard_surface [data-testid="stButtonGroup"]
    button:is([aria-pressed="true"],[aria-checked="true"],[data-testid$="Active"]) {
        background: rgba(167,139,250,.15) !important;
        color: #BDA5FF !important;
        border-color: #A78BFA !important;
    }
    .st-key-dashboard_surface button:is(:hover,:focus-visible) {
        outline: 1px solid #A78BFA;
    }
    .st-key-dashboard_surface button p,
    .st-key-dashboard_surface [data-testid="stWidgetLabel"] p {
        color: inherit !important; font-weight: 700;
    }
    </style>
    """
    css = css.replace("__DISPLAY__", "block" if image else "none")
    st.html(css.replace("__IMAGE__", f'url("{image}")' if image else "none"))

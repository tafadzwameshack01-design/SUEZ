"""
╔══════════════════════════════════════════════════════════════════════╗
║     ZEUS ⚡ NEURAL FOOTBALL INTELLIGENCE SYSTEM v4.0 ULTRA          ║
║  Multi-Line: OVER 0.5/1.5/2.5 · BTTS · Home Win · Away Win         ║
║  Adaptive AI Self-Learning · Multi-API: ESPN + TheSportsDB          ║
║  75+ World Leagues · Full Self-Automation · Zero Human Needed       ║
╚══════════════════════════════════════════════════════════════════════╝
"""

import streamlit as st
import requests
import sqlite3
import json
import pandas as pd
import numpy as np
import math
import os
from datetime import datetime, timedelta, timezone
from typing import Dict, List, Optional, Tuple, Any
import time
import hashlib

st.set_page_config(
    page_title="ZEUS ⚡ Neural Football AI",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
    menu_items={"About": "ZEUS Neural Football AI v4.0 ULTRA — Adaptive Learning · Multi-Bet · 75+ Leagues"},
)

# ═══════════════════════════════════════════════════════════════════════
#  CSS — Stadium-at-Night (v3 – multi-bet palette)
# ═══════════════════════════════════════════════════════════════════════
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Barlow+Condensed:wght@400;600;700&family=Barlow:wght@400;500&display=swap');

:root {
  --bg:       #040b04;
  --surface:  #0a160a;
  --card:     #0d1b0d;
  --border:   #183018;
  --green:    #39ff14;
  --green2:   #00c853;
  --gold:     #ffb300;
  --gold2:    #ff8f00;
  --cyan:     #00e5ff;
  --red:      #ff1744;
  --purple:   #ea80fc;
  --orange:   #ff6d00;
  --text:     #d4f0d4;
  --muted:    #4e724e;
}

html, body, .stApp { background: var(--bg) !important; font-family: 'Barlow', sans-serif; }

.stApp::before {
  content: '';
  position: fixed; inset: 0;
  background-image:
    linear-gradient(rgba(57,255,20,0.02) 1px, transparent 1px),
    linear-gradient(90deg, rgba(57,255,20,0.02) 1px, transparent 1px);
  background-size: 60px 60px;
  animation: gridMove 30s linear infinite;
  pointer-events: none; z-index: 0;
}
@keyframes gridMove { 100% { background-position: 60px 60px, 60px 60px; } }

#MainMenu, footer, header { visibility: hidden; }
.block-container { padding-top: 0.5rem !important; max-width: 1300px; position: relative; z-index: 1; }

/* ── Hero ─── */
.zeus-hero { text-align: center; padding: 22px 0 8px; }
.zeus-logo {
  font-family: 'Bebas Neue', cursive; font-size: 5.5rem; letter-spacing: 12px; line-height: 1;
  background: linear-gradient(135deg, #39ff14 0%, #69ff47 40%, #ffb300 100%);
  -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;
  animation: logoGlow 4s ease-in-out infinite;
}
@keyframes logoGlow {
  0%,100% { filter: drop-shadow(0 0 8px rgba(57,255,20,0.4)); }
  50%      { filter: drop-shadow(0 0 28px rgba(57,255,20,0.9)); }
}
.zeus-tagline { font-family:'Barlow Condensed',sans-serif; font-size:0.78rem; letter-spacing:4px; text-transform:uppercase; color:var(--muted); margin-top:4px; }
.zeus-version { font-family:'Barlow Condensed',sans-serif; font-size:0.66rem; letter-spacing:3px; text-transform:uppercase; color:var(--cyan); margin-top:2px; opacity:0.75; }
.zeus-bar { width:80px; height:2px; background:linear-gradient(90deg,transparent,var(--green),transparent); margin:12px auto 0; animation:barPulse 2s ease-in-out infinite; }
@keyframes barPulse { 0%,100%{width:80px;opacity:.6;} 50%{width:200px;opacity:1;} }

/* ── Metrics ─── */
.metrics-row { display:flex; gap:10px; margin:14px 0; flex-wrap:wrap; }
.metric-box { flex:1; min-width:90px; background:var(--surface); border:1px solid var(--border); border-radius:12px; padding:12px 14px; text-align:center; transition:border-color .3s; }
.metric-box:hover { border-color:var(--green); }
.metric-val { font-family:'Bebas Neue',cursive; font-size:2rem; color:var(--green); line-height:1; display:block; }
.metric-val.gold   { color:var(--gold); }
.metric-val.cyan   { color:var(--cyan); }
.metric-val.purple { color:var(--purple); }
.metric-val.red    { color:var(--red); }
.metric-lbl { font-family:'Barlow Condensed',sans-serif; font-size:0.67rem; color:var(--muted); text-transform:uppercase; letter-spacing:1.5px; }

/* ── Scan line ─── */
.scan-line { font-family:'Barlow Condensed',sans-serif; font-size:0.78rem; color:var(--green); letter-spacing:3px; text-transform:uppercase; text-align:center; padding:8px; animation:scanFade .9s ease-in-out infinite; }
@keyframes scanFade { 0%,100%{opacity:1;} 50%{opacity:0.2;} }

/* ── Pick cards ─── */
.pick-card {
  background:var(--card); border:1px solid var(--border); border-radius:18px; padding:22px 26px; margin:14px 0;
  position:relative; overflow:hidden; opacity:0;
  animation:cardReveal .5s ease forwards; transition:transform .25s, box-shadow .25s;
}
.pick-card:hover { transform:translateY(-4px); box-shadow:0 14px 44px rgba(57,255,20,.14); }
.pick-card:nth-child(1){animation-delay:.04s} .pick-card:nth-child(2){animation-delay:.12s}
.pick-card:nth-child(3){animation-delay:.20s} .pick-card:nth-child(4){animation-delay:.28s}
.pick-card:nth-child(5){animation-delay:.36s} .pick-card:nth-child(6){animation-delay:.44s}
.pick-card:nth-child(7){animation-delay:.52s}
@keyframes cardReveal { from{opacity:0;transform:translateY(18px);} to{opacity:1;transform:translateY(0);} }

/* Bet type colours */
.pick-card.elite  { border-color:var(--gold);   background:linear-gradient(135deg,#0d1b0d 0%,#1a1400 100%); animation:cardReveal .5s ease forwards,eliteGlow 3s ease-in-out infinite; }
.pick-card.strong { border-color:var(--green2); }
.pick-card.btts   { border-color:var(--purple); }
.pick-card.result { border-color:var(--cyan);   }
@keyframes eliteGlow { 0%,100%{box-shadow:0 0 16px rgba(255,179,0,.1);} 50%{box-shadow:0 0 44px rgba(255,179,0,.32);} }

.rank-badge { position:absolute; top:14px; right:20px; font-family:'Bebas Neue',cursive; font-size:4rem; line-height:1; color:rgba(57,255,20,.05); pointer-events:none; user-select:none; }

.card-league { font-family:'Barlow Condensed',sans-serif; font-size:0.7rem; letter-spacing:3px; text-transform:uppercase; color:var(--muted); margin-bottom:6px; }
.card-teams { font-family:'Bebas Neue',cursive; font-size:2rem; letter-spacing:3px; color:var(--text); line-height:1.1; margin-bottom:10px; }
.card-vs { color:var(--muted); font-size:1rem; padding:0 8px; }

/* Bet label colours by type */
.card-bet { font-family:'Barlow Condensed',sans-serif; font-weight:700; font-size:1.5rem; letter-spacing:1px; margin-bottom:12px; }
.bet-over05  { color:var(--cyan);   }
.bet-over15  { color:var(--green);  }
.bet-over25  { color:var(--gold);   }
.bet-btts    { color:var(--purple); }
.bet-home    { color:var(--green2); }
.bet-away    { color:var(--orange); }

.conf-track { background:rgba(255,255,255,.06); border-radius:999px; height:6px; margin:8px 0 10px; overflow:hidden; }
.conf-fill  { height:100%; border-radius:999px; animation:fillBar 1.2s cubic-bezier(.22,1,.36,1) forwards; transform-origin:left; }
.conf-fill.elite  { background:linear-gradient(90deg,var(--gold2),var(--gold)); }
.conf-fill.strong { background:linear-gradient(90deg,var(--green2),var(--green)); }
.conf-fill.btts   { background:linear-gradient(90deg,#7b1fa2,var(--purple)); }
.conf-fill.result { background:linear-gradient(90deg,#006064,var(--cyan)); }
@keyframes fillBar { from{width:0 !important;} }

.conf-row { display:flex; justify-content:space-between; align-items:center; margin-bottom:4px; }
.conf-pct { font-family:'Bebas Neue',cursive; font-size:1.6rem; letter-spacing:2px; }
.conf-pct.elite  { color:var(--gold); }
.conf-pct.strong { color:var(--green); }
.conf-pct.btts   { color:var(--purple); }
.conf-pct.result { color:var(--cyan); }

.tier-chip { font-family:'Barlow Condensed',sans-serif; font-size:0.7rem; font-weight:700; letter-spacing:2px; text-transform:uppercase; padding:3px 10px; border-radius:999px; }
.tier-chip.elite  { background:rgba(255,179,0,.15);  color:var(--gold);   border:1px solid rgba(255,179,0,.4); }
.tier-chip.strong { background:rgba(57,255,20,.1);   color:var(--green);  border:1px solid rgba(57,255,20,.3); }
.tier-chip.btts   { background:rgba(234,128,252,.1); color:var(--purple); border:1px solid rgba(234,128,252,.3); }
.tier-chip.result { background:rgba(0,229,255,.1);   color:var(--cyan);   border:1px solid rgba(0,229,255,.3); }

.pills-row { display:flex; gap:6px; flex-wrap:wrap; margin-top:10px; }
.pill { font-family:'Barlow Condensed',sans-serif; font-size:0.73rem; letter-spacing:1px; padding:3px 9px; border-radius:6px; white-space:nowrap; }
.pill-time  { background:rgba(57,255,20,.08);  color:var(--green);  border:1px solid rgba(57,255,20,.2); }
.pill-xg    { background:rgba(255,179,0,.08);  color:var(--gold);   border:1px solid rgba(255,179,0,.2); }
.pill-pois  { background:rgba(0,229,255,.08);  color:var(--cyan);   border:1px solid rgba(0,229,255,.2); }
.pill-btts  { background:rgba(41,182,246,.08); color:#29b6f6;       border:1px solid rgba(41,182,246,.2); }
.pill-form  { background:rgba(234,128,252,.08);color:var(--purple); border:1px solid rgba(234,128,252,.2); }
.pill-h2h   { background:rgba(255,64,64,.08);  color:#ff6464;       border:1px solid rgba(255,64,64,.2); }
.pill-games { background:rgba(255,255,255,.04);color:var(--muted);  border:1px solid rgba(255,255,255,.08); }
.pill-learn { background:rgba(0,200,83,.08);   color:#00c853;       border:1px solid rgba(0,200,83,.2); }

.ai-grid { display:grid; grid-template-columns:repeat(3,1fr); gap:6px; margin-top:10px; }
.ai-factor { background:rgba(57,255,20,.04); border:1px solid rgba(57,255,20,.1); border-radius:8px; padding:6px 8px; text-align:center; }
.ai-factor-val { font-family:'Bebas Neue',cursive; font-size:1.1rem; color:var(--green); display:block; line-height:1; }
.ai-factor-val.gold   { color:var(--gold); }
.ai-factor-val.cyan   { color:var(--cyan); }
.ai-factor-val.purple { color:var(--purple); }
.ai-factor-lbl { font-family:'Barlow Condensed',sans-serif; font-size:0.62rem; color:var(--muted); text-transform:uppercase; letter-spacing:1px; }

.card-reason { font-family:'Barlow',sans-serif; font-size:0.8rem; color:var(--muted); margin-top:10px; line-height:1.55; border-left:2px solid var(--border); padding-left:10px; }
.countdown { font-family:'Bebas Neue',cursive; font-size:0.85rem; letter-spacing:2px; color:var(--green); }
.no-picks { text-align:center; padding:52px 24px; font-family:'Barlow Condensed',sans-serif; font-size:1.1rem; color:var(--muted); letter-spacing:2px; }
.no-picks-icon { font-size:3rem; display:block; margin-bottom:12px; }
.learn-badge { display:inline-block; background:rgba(0,200,83,.1); border:1px solid rgba(0,200,83,.3); border-radius:8px; padding:4px 10px; font-family:'Barlow Condensed',sans-serif; font-size:0.72rem; color:#00c853; letter-spacing:2px; text-transform:uppercase; }

hr { border-color:rgba(57,255,20,.08) !important; }
.stTabs [data-baseweb="tab-list"] { background:var(--surface); border-radius:12px; padding:4px; gap:2px; border:1px solid var(--border); }
.stTabs [data-baseweb="tab"] { border-radius:8px; font-family:'Barlow Condensed',sans-serif; letter-spacing:1px; color:var(--muted); font-size:.9rem; }
.stTabs [aria-selected="true"] { background:rgba(57,255,20,.12) !important; color:var(--green) !important; }
</style>
""", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════
#  CONSTANTS
# ═══════════════════════════════════════════════════════════════════════
ESPN_SOCCER  = "https://site.api.espn.com/apis/site/v2/sports/soccer"
TSDB_BASE    = "https://www.thesportsdb.com/api/v1/json/3"  # free key=3
CAT_OFFSET   = timedelta(hours=2)   # UTC+2
WINDOW_HOURS = 8
MIN_GAMES    = 5
HISTORY_GAMES= 38
TOP_N        = 7
LEARNING_RATE= 0.018  # aggressive learning — fix mistakes fast
WEIGHTS_FILE = "/tmp/zeus_weights_v4.json"  # container-session persistence

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124.0 Safari/537.36",
    "Accept": "application/json",
}

# ── Bet type registry ─────────────────────────────────────────────────
# gate = minimum composite confidence% required to be shown
BET_TYPES: Dict[str, Dict] = {
    "OVER_05":  {"label": "OVER 0.5 Goals",      "line": 0.5,  "gate": 88.0, "css": "over05",  "emoji": "⚡"},
    "OVER_15":  {"label": "OVER 1.5 Goals",      "line": 1.5,  "gate": 84.0, "css": "over15",  "emoji": "⚽"},
    "OVER_25":  {"label": "OVER 2.5 Goals",      "line": 2.5,  "gate": 65.0, "css": "over25",  "emoji": "🔥"},
    "BTTS_YES": {"label": "Both Teams Score",     "line": None, "gate": 70.0, "css": "btts",    "emoji": "🎯"},
    "HOME_WIN": {"label": "Home Win",             "line": None, "gate": 74.0, "css": "home",    "emoji": "🏠"},
    "AWAY_WIN": {"label": "Away Win",             "line": None, "gate": 74.0, "css": "away",    "emoji": "✈️"},
}

# Default factor weights per bet type (sum = 1.0)
DEFAULT_WEIGHTS: Dict[str, Dict[str, float]] = {
    "OVER_05": {
        "poisson_p":  0.50, "hist_rate":  0.20, "form":    0.10,
        "streak":     0.10, "btts":       0.05, "h2h":     0.05,
    },
    "OVER_15": {
        "poisson_p":  0.40, "hist_rate":  0.28, "xg_norm": 0.16,
        "form":       0.06, "btts":       0.05, "h2h":     0.05,
    },
    "OVER_25": {
        "poisson_p":  0.35, "hist_rate":  0.25, "xg_norm": 0.20,
        "btts":       0.10, "form":       0.05, "h2h":     0.05,
    },
    "BTTS_YES": {
        "poisson_btts": 0.40, "hist_btts": 0.35, "xg_balance": 0.10,
        "form":         0.10, "h2h":       0.05,
    },
    "HOME_WIN": {
        "poisson_hw":  0.45, "hist_hw":   0.25, "form_diff": 0.15,
        "xg_diff":     0.10, "h2h":       0.05,
    },
    "AWAY_WIN": {
        "poisson_aw":  0.45, "hist_aw":   0.25, "form_diff": 0.15,
        "xg_diff":     0.10, "h2h":       0.05,
    },
}

# ── 75-League universe ────────────────────────────────────────────────
LEAGUES: List[Tuple[str, str, str]] = [
    # Top 5 Europe
    ("eng.1","Premier League","🏴󠁧󠁢󠁥󠁮󠁧󠁿"), ("eng.2","Championship","🏴󠁧󠁢󠁥󠁮󠁧󠁿"), ("eng.3","League One","🏴󠁧󠁢󠁥󠁮󠁧󠁿"), ("eng.4","League Two","🏴󠁧󠁢󠁥󠁮󠁧󠁿"),
    ("esp.1","La Liga","🇪🇸"), ("esp.2","Segunda División","🇪🇸"),
    ("ger.1","Bundesliga","🇩🇪"), ("ger.2","2. Bundesliga","🇩🇪"), ("ger.3","3. Liga","🇩🇪"),
    ("ita.1","Serie A","🇮🇹"), ("ita.2","Serie B","🇮🇹"),
    ("fra.1","Ligue 1","🇫🇷"), ("fra.2","Ligue 2","🇫🇷"),
    # Wider Europe
    ("ned.1","Eredivisie","🇳🇱"), ("ned.2","Eerste Divisie","🇳🇱"),
    ("por.1","Primeira Liga","🇵🇹"), ("por.2","Liga Portugal 2","🇵🇹"),
    ("sco.1","Scottish Premiership","🏴󠁧󠁢󠁳󠁣󠁴󠁿"), ("sco.2","Scottish Championship","🏴󠁧󠁢󠁳󠁣󠁴󠁿"),
    ("tur.1","Süper Lig","🇹🇷"), ("tur.2","TFF First League","🇹🇷"),
    ("bel.1","Belgian Pro League","🇧🇪"), ("gre.1","Super League Greece","🇬🇷"),
    ("ukr.1","Ukrainian Premier","🇺🇦"), ("den.1","Superligaen","🇩🇰"),
    ("swe.1","Allsvenskan","🇸🇪"), ("nor.1","Eliteserien","🇳🇴"),
    ("aut.1","Austrian Bundesliga","🇦🇹"), ("sui.1","Swiss Super League","🇨🇭"),
    ("cze.1","Czech First League","🇨🇿"), ("pol.1","Ekstraklasa","🇵🇱"),
    ("rou.1","Liga 1 Romania","🇷🇴"), ("srb.1","Serbian SuperLiga","🇷🇸"),
    ("hun.1","OTP Bank Liga","🇭🇺"), ("bul.1","First Professional League","🇧🇬"),
    ("cro.1","HNL Croatia","🇭🇷"), ("svk.1","Fortuna Liga Slovakia","🇸🇰"),
    ("fin.1","Veikkausliiga","🇫🇮"), ("isr.1","Israeli Premier","🇮🇱"),
    ("rus.1","Russian Premier","🇷🇺"),
    # Americas
    ("usa.1","MLS","🇺🇸"), ("usa.2","USL Championship","🇺🇸"),
    ("mex.1","Liga MX","🇲🇽"), ("mex.2","Ascenso MX","🇲🇽"),
    ("bra.1","Brasileirão","🇧🇷"), ("bra.2","Série B","🇧🇷"),
    ("arg.1","Primera División","🇦🇷"), ("col.1","Liga Betplay","🇨🇴"),
    ("chi.1","Primera Chile","🇨🇱"), ("ecu.1","Liga Pro Ecuador","🇪🇨"),
    ("per.1","Liga 1 Peru","🇵🇪"), ("uru.1","Uruguay Primera","🇺🇾"),
    ("ven.1","Liga Futve","🇻🇪"), ("par.1","División Profesional","🇵🇾"),
    # Asia / Pacific
    ("jpn.1","J1 League","🇯🇵"), ("jpn.2","J2 League","🇯🇵"),
    ("kor.1","K League 1","🇰🇷"), ("chn.1","Chinese Super League","🇨🇳"),
    ("aus.1","A-League","🇦🇺"), ("ind.1","Indian Super League","🇮🇳"),
    ("tha.1","Thai League 1","🇹🇭"), ("mys.1","Super League Malaysia","🇲🇾"),
    # Middle East / Africa
    ("sau.1","Saudi Pro League","🇸🇦"), ("uae.1","UAE Pro League","🇦🇪"),
    ("egy.1","Egyptian Premier","🇪🇬"), ("rsa.1","PSL South Africa","🇿🇦"),
    ("mar.1","Botola Pro Morocco","🇲🇦"), ("nga.1","NPFL Nigeria","🇳🇬"),
    ("qat.1","Qatar Stars League","🇶🇦"),
    # Continental / Cups
    ("uefa.champions","Champions League","🏆"), ("uefa.europa","Europa League","🟠"),
    ("uefa.europaconference","Conference League","🟢"),
    ("conmebol.libertadores","Copa Libertadores","🏆"),
    ("concacaf.champions","CONCACAF Champions","🌎"),
]


# ═══════════════════════════════════════════════════════════════════════
#  POISSON MATHEMATICS ENGINE
# ═══════════════════════════════════════════════════════════════════════

def _pois_pmf(k: int, lam: float) -> float:
    if lam <= 0:
        return 1.0 if k == 0 else 0.0
    try:
        return (lam ** k) * math.exp(-lam) / math.factorial(k)
    except Exception:
        return 0.0


def poisson_over_line(lam_home: float, lam_away: float, line: float) -> float:
    """P(total goals > line)"""
    p_under = 0.0
    for h in range(13):
        for a in range(13):
            if (h + a) <= line:
                p_under += _pois_pmf(h, max(0.01, lam_home)) * _pois_pmf(a, max(0.01, lam_away))
    return max(0.0, min(1.0, 1.0 - p_under))


def poisson_btts(lam_home: float, lam_away: float) -> float:
    """P(home ≥ 1 AND away ≥ 1)"""
    p_home_0 = _pois_pmf(0, max(0.01, lam_home))
    p_away_0 = _pois_pmf(0, max(0.01, lam_away))
    return max(0.0, min(1.0, (1 - p_home_0) * (1 - p_away_0)))


def poisson_home_win(lam_home: float, lam_away: float) -> float:
    """P(home goals > away goals)"""
    p = 0.0
    for h in range(13):
        for a in range(13):
            if h > a:
                p += _pois_pmf(h, max(0.01, lam_home)) * _pois_pmf(a, max(0.01, lam_away))
    return max(0.0, min(1.0, p))


def poisson_away_win(lam_home: float, lam_away: float) -> float:
    """P(away goals > home goals)"""
    p = 0.0
    for h in range(13):
        for a in range(13):
            if a > h:
                p += _pois_pmf(h, max(0.01, lam_home)) * _pois_pmf(a, max(0.01, lam_away))
    return max(0.0, min(1.0, p))


def safe_mean(lst: list) -> float:
    return float(np.mean(lst)) if lst else 0.0


# ═══════════════════════════════════════════════════════════════════════
#  DATABASE — full schema + auto-migration
# ═══════════════════════════════════════════════════════════════════════

@st.cache_resource
def get_db() -> sqlite3.Connection:
    conn = sqlite3.connect("zeus_v3.db", check_same_thread=False)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS api_cache (
            cache_key TEXT PRIMARY KEY, data TEXT, ts REAL
        )
    """)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS picks_log (
            id           TEXT PRIMARY KEY,
            match        TEXT,
            league       TEXT,
            league_id    TEXT,
            bet          TEXT,
            bet_type     TEXT DEFAULT 'OVER_25',
            xg_total     REAL,
            confidence   REAL,
            kickoff      TEXT,
            result       TEXT DEFAULT 'pending',
            home_score   INTEGER DEFAULT -1,
            away_score   INTEGER DEFAULT -1,
            factors_json TEXT DEFAULT '{}',
            logged_at    TEXT
        )
    """)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS model_weights (
            bet_type TEXT,
            factor   TEXT,
            weight   REAL,
            wins     INTEGER DEFAULT 0,
            losses   INTEGER DEFAULT 0,
            updates  INTEGER DEFAULT 0,
            PRIMARY KEY (bet_type, factor)
        )
    """)

    # Auto-migrate older picks_log if needed
    for col, defval in [
        ("bet_type","'OVER_25'"), ("home_score","-1"),
        ("away_score","-1"), ("factors_json","'{}'"),
    ]:
        try:
            conn.execute(f"ALTER TABLE picks_log ADD COLUMN {col} TEXT DEFAULT {defval}")
        except Exception:
            pass

    conn.commit()
    _init_weights(conn)
    return conn


def _init_weights(conn: sqlite3.Connection):
    """Seed default weights if not yet stored."""
    for bet_type, factors in DEFAULT_WEIGHTS.items():
        for factor, w in factors.items():
            conn.execute(
                "INSERT OR IGNORE INTO model_weights (bet_type,factor,weight) VALUES (?,?,?)",
                (bet_type, factor, w)
            )
    conn.commit()


# ═══════════════════════════════════════════════════════════════════════
#  WEIGHTS FILE PERSISTENCE — survives Streamlit Cloud reboots
#  (SQLite resets on container restart; /tmp persists within session)
# ═══════════════════════════════════════════════════════════════════════

def save_weights_to_file():
    """Snapshot current DB weights to /tmp for cross-reload persistence."""
    try:
        conn = get_db()
        rows = conn.execute(
            "SELECT bet_type, factor, weight, wins, losses, updates FROM model_weights"
        ).fetchall()
        if not rows:
            return
        data: Dict = {}
        for bt, f, w, wins, losses, upd in rows:
            data.setdefault(bt, {})[f] = {
                "weight": w, "wins": wins, "losses": losses, "updates": upd
            }
        payload = {
            "version": 4,
            "saved_at": datetime.now(timezone.utc).isoformat(),
            "total_updates": sum(v["updates"] for bt in data.values() for v in bt.values()),
            "weights": data,
        }
        with open(WEIGHTS_FILE, "w") as fh:
            json.dump(payload, fh, indent=2)
    except Exception:
        pass


def restore_weights_from_file() -> bool:
    """
    On fresh DB (just created / container restart), reload weights from /tmp.
    Returns True if weights were restored, False otherwise.
    """
    try:
        if not os.path.exists(WEIGHTS_FILE):
            return False
        with open(WEIGHTS_FILE) as fh:
            payload = json.load(fh)
        if payload.get("version") != 4:
            return False
        conn = get_db()
        # Only restore if DB has no learned updates yet
        db_updates = conn.execute("SELECT COALESCE(SUM(updates),0) FROM model_weights").fetchone()[0]
        if db_updates > 0:
            return False   # DB already has real data
        weights_data = payload.get("weights", {})
        for bt, factors in weights_data.items():
            for factor, vals in factors.items():
                conn.execute(
                    """UPDATE model_weights
                       SET weight=?, wins=?, losses=?, updates=?
                       WHERE bet_type=? AND factor=?""",
                    (vals["weight"], vals["wins"], vals["losses"], vals["updates"], bt, factor)
                )
        conn.commit()
        return True
    except Exception:
        return False


def get_weights(bet_type: str) -> Dict[str, float]:
    conn = get_db()
    rows = conn.execute(
        "SELECT factor, weight FROM model_weights WHERE bet_type=?", (bet_type,)
    ).fetchall()
    if not rows:
        return DEFAULT_WEIGHTS.get(bet_type, {})
    w = {r[0]: r[1] for r in rows}
    # Normalize to sum to 1.0
    total = sum(w.values())
    if total > 0:
        w = {k: v / total for k, v in w.items()}
    return w


def update_weights(bet_type: str, factors: Dict[str, float], won: bool):
    """
    Online gradient update — nudge weights based on which factors
    contributed most to a winning / losing pick.
    ASYMMETRY: Learn MORE aggressively from losses (0.5× win, 1.0× loss)
    so the model rapidly corrects bad prediction patterns.
    """
    conn = get_db()
    current = get_weights(bet_type)
    signal = 0.5 if won else -1.0   # punish losses HARD, reinforce wins gently

    new_w = {}
    for factor, val in factors.items():
        if factor not in current:
            continue
        # contribution: positive = factor was bullish (>0.5), negative = bearish
        contribution = (val - 0.5)
        delta = LEARNING_RATE * signal * contribution
        new_w[factor] = max(0.02, min(0.70, current[factor] + delta))

    # Re-normalise
    total = sum(new_w.values())
    if total > 0:
        new_w = {k: v / total for k, v in new_w.items()}

    for factor, weight in new_w.items():
        result_col = "wins" if won else "losses"
        conn.execute(
            f"""UPDATE model_weights
                SET weight=?, {result_col}={result_col}+1, updates=updates+1
                WHERE bet_type=? AND factor=?""",
            (weight, bet_type, factor)
        )
    conn.commit()

    # Persist to /tmp so weights survive container reloads
    save_weights_to_file()


# ── Cache helpers ─────────────────────────────────────────────────────
def cache_get(key: str, ttl: int) -> Optional[Any]:
    try:
        conn = get_db()
        row = conn.execute("SELECT data, ts FROM api_cache WHERE cache_key=?", (key,)).fetchone()
        if row and (time.time() - row[1]) < ttl:
            return json.loads(row[0])
    except Exception:
        pass
    return None


def cache_set(key: str, data: Any):
    try:
        conn = get_db()
        conn.execute("INSERT OR REPLACE INTO api_cache VALUES (?,?,?)",
                     (key, json.dumps(data, default=str), time.time()))
        conn.commit()
    except Exception:
        pass


def save_pick(pick: Dict):
    try:
        pid = hashlib.md5(f"{pick['match']}{pick['kickoff_utc']}{pick['bet_type']}".encode()).hexdigest()[:12]
        conn = get_db()
        conn.execute("""
            INSERT OR IGNORE INTO picks_log
            (id,match,league,league_id,bet,bet_type,xg_total,confidence,kickoff,factors_json,logged_at)
            VALUES (?,?,?,?,?,?,?,?,?,?,?)
        """, (
            pid, pick["match"], pick["league"], pick.get("league_id",""),
            pick["bet"], pick["bet_type"], pick["xg_total"], pick["confidence"],
            pick["kickoff_utc"], json.dumps(pick.get("factors",{})),
            datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        ))
        conn.commit()
    except Exception:
        pass


# ═══════════════════════════════════════════════════════════════════════
#  TIME HELPERS
# ═══════════════════════════════════════════════════════════════════════

def now_utc() -> datetime:
    return datetime.now(timezone.utc)


def to_cat(utc_str: str) -> str:
    try:
        dt = datetime.fromisoformat(utc_str.replace("Z", "+00:00"))
        return (dt + CAT_OFFSET).strftime("%d %b · %H:%M CAT")
    except Exception:
        return "—"


def parse_utc(utc_str: str) -> Optional[datetime]:
    try:
        return datetime.fromisoformat(utc_str.replace("Z", "+00:00"))
    except Exception:
        return None


def in_window(utc_str: str) -> bool:
    dt = parse_utc(utc_str)
    if not dt:
        return False
    n = now_utc()
    return n <= dt <= n + timedelta(hours=WINDOW_HOURS)


def minutes_to_kickoff(utc_str: str) -> int:
    dt = parse_utc(utc_str)
    if not dt:
        return 9999
    return max(0, int((dt - now_utc()).total_seconds() / 60))


# ═══════════════════════════════════════════════════════════════════════
#  API HELPERS
# ═══════════════════════════════════════════════════════════════════════

def safe_get(url: str, params: Dict = None, timeout: int = 10) -> Optional[Dict]:
    try:
        r = requests.get(url, headers=HEADERS, params=params, timeout=timeout)
        r.raise_for_status()
        return r.json()
    except Exception:
        return None


def _parse_score(raw) -> int:
    if raw is None:
        return 0
    if isinstance(raw, dict):
        raw = raw.get("value", raw.get("displayValue", 0))
    try:
        return int(float(str(raw)))
    except (ValueError, TypeError):
        return 0


# ═══════════════════════════════════════════════════════════════════════
#  ESPN DATA FETCHERS
# ═══════════════════════════════════════════════════════════════════════

def fetch_scoreboard(league_id: str) -> List[Dict]:
    result = []
    for delta in [0, 1]:
        date_str = (now_utc() + timedelta(days=delta)).strftime("%Y%m%d")
        key = f"sb_{league_id}_{date_str}"
        cached = cache_get(key, ttl=300)
        if cached is not None:
            result.extend(cached)
            continue
        data = safe_get(f"{ESPN_SOCCER}/{league_id}/scoreboard", params={"dates": date_str})
        if not data:
            continue
        events = []
        for ev in data.get("events", []):
            comps = ev.get("competitions", [])
            if not comps:
                continue
            comp = comps[0]
            competitors = comp.get("competitors", [])
            if len(competitors) < 2:
                continue
            home_c = next((c for c in competitors if c.get("homeAway") == "home"), competitors[0])
            away_c = next((c for c in competitors if c.get("homeAway") == "away"), competitors[1])
            status_type = comp.get("status", {}).get("type", {})
            events.append({
                "event_id":  ev.get("id", ""),
                "date":      ev.get("date", ""),
                "home_id":   str(home_c.get("team", {}).get("id", "")),
                "home_name": home_c.get("team", {}).get("displayName", ""),
                "away_id":   str(away_c.get("team", {}).get("id", "")),
                "away_name": away_c.get("team", {}).get("displayName", ""),
                "status":    status_type.get("name", ""),
                "completed": status_type.get("completed", False),
                "league_id": league_id,
            })
        cache_set(key, events)
        result.extend(events)
    return result


def fetch_team_schedule_espn(league_id: str, team_id: str) -> List[Dict]:
    date_tag = now_utc().strftime("%Y%m%d")
    key = f"sched_{league_id}_{team_id}_{date_tag}"
    cached = cache_get(key, ttl=3600)
    if cached is not None:
        return cached

    data = safe_get(f"{ESPN_SOCCER}/{league_id}/teams/{team_id}/schedule")
    if not data:
        return []

    games = []
    for ev in data.get("events", []):
        comps = ev.get("competitions", [])
        if not comps:
            continue
        comp = comps[0]
        if not comp.get("status", {}).get("type", {}).get("completed", False):
            continue
        competitors = comp.get("competitors", [])
        if len(competitors) < 2:
            continue
        home_c = next((c for c in competitors if c.get("homeAway") == "home"), competitors[0])
        away_c = next((c for c in competitors if c.get("homeAway") == "away"), competitors[1])
        hs = _parse_score(home_c.get("score"))
        as_ = _parse_score(away_c.get("score"))
        games.append({
            "date":       ev.get("date", ""),
            "home_name":  home_c.get("team", {}).get("displayName", ""),
            "away_name":  away_c.get("team", {}).get("displayName", ""),
            "home_score": hs,
            "away_score": as_,
            "total":      hs + as_,
        })

    games.sort(key=lambda g: g["date"])
    games = games[-HISTORY_GAMES:]
    cache_set(key, games)
    return games


def fetch_tsdb_team_last15(team_name: str) -> List[Dict]:
    """
    TheSportsDB free tier — search team then pull last events.
    Used as supplementary data when ESPN schedule is thin.
    """
    key = f"tsdb_{hashlib.md5(team_name.encode()).hexdigest()[:8]}"
    cached = cache_get(key, ttl=7200)
    if cached is not None:
        return cached

    # Step 1: find team ID
    sr = safe_get(f"{TSDB_BASE}/searchteams.php", params={"t": team_name}, timeout=6)
    if not sr or not sr.get("teams"):
        return []
    team_id = sr["teams"][0].get("idTeam", "")
    if not team_id:
        return []

    # Step 2: last 15 events
    er = safe_get(f"{TSDB_BASE}/eventslast15.php", params={"id": team_id}, timeout=6)
    if not er or not er.get("results"):
        return []

    games = []
    for ev in er["results"]:
        try:
            hs  = int(ev.get("intHomeScore", 0) or 0)
            as_ = int(ev.get("intAwayScore", 0) or 0)
            home = ev.get("strHomeTeam", "")
            away = ev.get("strAwayTeam", "")
            date = ev.get("dateEvent", "")
            if not home or not away:
                continue
            games.append({
                "date": date,
                "home_name":  home,
                "away_name":  away,
                "home_score": hs,
                "away_score": as_,
                "total":      hs + as_,
            })
        except Exception:
            pass

    cache_set(key, games)
    return games


def fetch_team_schedule(league_id: str, team_id: str, team_name: str) -> List[Dict]:
    """
    Multi-API fetch: ESPN primary → TheSportsDB supplement.
    Returns combined de-duplicated history sorted by date.
    """
    espn_games = fetch_team_schedule_espn(league_id, team_id)

    if len(espn_games) >= MIN_GAMES:
        return espn_games

    # Supplement with TheSportsDB
    tsdb_games = fetch_tsdb_team_last15(team_name)
    if not tsdb_games:
        return espn_games

    # Deduplicate by approximate date+teams key
    seen = set()
    combined = []
    for g in espn_games + tsdb_games:
        k = f"{g['date'][:10]}_{g.get('home_name','')}_{g.get('away_name','')}"
        if k not in seen:
            seen.add(k)
            combined.append(g)

    combined.sort(key=lambda g: g.get("date", ""))
    return combined[-HISTORY_GAMES:]


# ═══════════════════════════════════════════════════════════════════════
#  ZEUS STATISTICS ENGINE v3.0
# ═══════════════════════════════════════════════════════════════════════

def team_stats(games: List[Dict], team_name: str) -> Optional[Dict]:
    completed = [g for g in games
                 if g.get("total", 0) >= 0
                 and (g.get("home_score", -1) >= 0 or g.get("away_score", -1) >= 0)]

    if len(completed) < MIN_GAMES:
        return None

    home_games = [g for g in completed if g.get("home_name", "") == team_name]
    away_games = [g for g in completed if g.get("away_name", "") == team_name]

    def _split_stats(gl, scored_key, conceded_key):
        if not gl:
            return None, None, None, None, None, None, None
        sc  = [g[scored_key]   for g in gl]
        co  = [g[conceded_key] for g in gl]
        tot = [s + c for s, c in zip(sc, co)]
        n   = len(gl)
        return (
            safe_mean(sc),
            safe_mean(co),
            sum(1 for t in tot if t > 0.5) / n,                        # over 0.5
            sum(1 for t in tot if t > 1.5) / n,                        # over 1.5  ← NEW
            sum(1 for t in tot if t > 2.5) / n,                        # over 2.5  ← NEW
            sum(1 for s, c in zip(sc, co) if s > 0 and c > 0) / n,    # btts
            sum(1 for c in co if c == 0) / n,                          # clean-sheet rate ← NEW
        )

    h_sc, h_co, h_over05, h_over15, h_over25, h_btts, h_cs = _split_stats(home_games, "home_score", "away_score")
    a_sc, a_co, a_over05, a_over15, a_over25, a_btts, a_cs = _split_stats(away_games, "away_score", "home_score")

    # ── Overall stats ────────────────────────────────────────────
    all_sc, all_co, all_tot = [], [], []
    for g in completed:
        is_home = g.get("home_name", "") == team_name
        sc  = g["home_score"] if is_home else g["away_score"]
        co  = g["away_score"] if is_home else g["home_score"]
        all_sc.append(sc); all_co.append(co); all_tot.append(sc + co)

    n = len(completed)
    avg_sc     = safe_mean(all_sc)
    avg_co     = safe_mean(all_co)
    avg_tot    = safe_mean(all_tot)

    over05_r   = sum(1 for t in all_tot if t > 0.5) / n
    over15_r   = sum(1 for t in all_tot if t > 1.5) / n
    over25_r   = sum(1 for t in all_tot if t > 2.5) / n
    btts_r     = sum(1 for s, c in zip(all_sc, all_co) if s > 0 and c > 0) / n
    cs_r       = sum(1 for c in all_co if c == 0) / n   # clean sheet rate
    wins_r     = sum(1 for s, c in zip(all_sc, all_co) if s > c) / n

    # Form (last 5 vs rest) — only compare when there's a meaningful "older" baseline
    if n > 5:
        recent5    = all_tot[-5:]
        older      = all_tot[:-5]
        form_score = max(0.0, min(1.0, 0.5 + (safe_mean(recent5) - safe_mean(older)) / 4.0))
    else:
        # Insufficient history for a meaningful comparison — use neutral form
        form_score = 0.5
    last3_avg  = safe_mean(all_tot[-3:]) if n >= 3 else avg_tot

    # Streak counters
    streak_over05 = streak_over15 = streak_over25 = streak_btts = 0
    for s, c in zip(reversed(all_sc), reversed(all_co)):
        t = s + c
        if t > 0.5: streak_over05 += 1
        else: streak_over05 = 0; break
    for s, c in zip(reversed(all_sc), reversed(all_co)):
        t = s + c
        if t > 1.5: streak_over15 += 1
        else: streak_over15 = 0; break
    for s, c in zip(reversed(all_sc), reversed(all_co)):
        t = s + c
        if t > 2.5: streak_over25 += 1
        else: streak_over25 = 0; break
    for s, c in zip(reversed(all_sc), reversed(all_co)):
        if s > 0 and c > 0: streak_btts += 1
        else: streak_btts = 0; break

    return {
        "n": n, "n_home": len(home_games), "n_away": len(away_games),
        "avg_scored":  avg_sc, "avg_conceded": avg_co, "avg_total": avg_tot,
        "over05_rate": over05_r, "over15_rate": over15_r,
        "over25_rate": over25_r, "btts_rate": btts_r,
        "cs_rate": cs_r, "wins_rate": wins_r,
        # Venue splits (home at home)
        "home_avg_scored":   h_sc     if h_sc     is not None else avg_sc,
        "home_avg_conceded": h_co     if h_co     is not None else avg_co,
        "home_over05_rate":  h_over05 if h_over05 is not None else over05_r,
        "home_over15_rate":  h_over15 if h_over15 is not None else over15_r,
        "home_over25_rate":  h_over25 if h_over25 is not None else over25_r,
        "home_btts_rate":    h_btts   if h_btts   is not None else btts_r,
        "home_cs_rate":      h_cs     if h_cs     is not None else cs_r,
        # Venue splits (away away)
        "away_avg_scored":   a_sc     if a_sc     is not None else avg_sc,
        "away_avg_conceded": a_co     if a_co     is not None else avg_co,
        "away_over05_rate":  a_over05 if a_over05 is not None else over05_r,
        "away_over15_rate":  a_over15 if a_over15 is not None else over15_r,
        "away_over25_rate":  a_over25 if a_over25 is not None else over25_r,
        "away_btts_rate":    a_btts   if a_btts   is not None else btts_r,
        "away_cs_rate":      a_cs     if a_cs     is not None else cs_r,
        # Form
        "form_score": form_score, "last3_avg": last3_avg,
        # Streaks
        "streak_over05": streak_over05, "streak_over15": streak_over15,
        "streak_over25": streak_over25, "streak_btts": streak_btts,
    }


def get_h2h_stats(home_sched, away_sched, home_name, away_name):
    """Returns dict of H2H rates (None if < 3 meetings)."""
    seen, totals, home_wins, away_wins, bttss = set(), [], [], [], []
    for g in home_sched + away_sched:
        gk = f"{g.get('date','')[:10]}_{g.get('home_name','')}_{g.get('away_name','')}"
        if gk in seen:
            continue
        seen.add(gk)
        names = {g.get("home_name", ""), g.get("away_name", "")}
        if {home_name, away_name} != names:
            continue
        hs, as_ = g.get("home_score", 0), g.get("away_score", 0)
        t = hs + as_
        totals.append(t)
        home_wins.append(1 if hs > as_ else 0)
        away_wins.append(1 if as_ > hs else 0)
        bttss.append(1 if hs > 0 and as_ > 0 else 0)

    if len(totals) < 3:
        return None
    n = len(totals)
    return {
        "over05": sum(1 for t in totals if t > 0.5) / n,
        "over15": sum(1 for t in totals if t > 1.5) / n,
        "over25": sum(1 for t in totals if t > 2.5) / n,
        "btts":   sum(bttss) / n,
        "home_w": sum(home_wins) / n,
        "away_w": sum(away_wins) / n,
        "count":  n,
    }


# ═══════════════════════════════════════════════════════════════════════
#  OVER_15 BULLETPROOF PRE-FILTER — 8 hard gates before confidence calc
#  Returns rejection reason (str) if pick should be discarded, else None
# ═══════════════════════════════════════════════════════════════════════

def prefilter_over15(
    home_st: Dict, away_st: Dict,
    xg_h: float, xg_a: float,
    h2h: Optional[Dict]
) -> Optional[str]:
    """
    Eight hard gates applied BEFORE the weighted confidence formula.
    Any single failure → pick is silently discarded.
    This is the reason OVER_15 should take a miracle to lose.
    """
    total_xg = xg_h + xg_a

    # GATE 1 — Minimum combined xG: games predicted to score < 2 goals are risky
    if total_xg < 1.85:
        return f"xG {total_xg:.2f} < 1.85 floor"

    # GATE 2 — Poisson model must strongly agree (independent mathematical check)
    pois_p = poisson_over_line(xg_h, xg_a, 1.5)
    if pois_p < 0.67:
        return f"Poisson P(O1.5) {pois_p*100:.1f}% < 67% minimum"

    # GATE 3 — Home team OVER_15 rate AT HOME must be >= 52%
    home_o15 = home_st.get("home_over15_rate", home_st.get("over15_rate", 0.5))
    if home_o15 < 0.52:
        return f"Home OVER1.5 rate (home) {home_o15*100:.0f}% < 52%"

    # GATE 4 — Away team OVER_15 rate AWAY must be >= 48%
    away_o15 = away_st.get("away_over15_rate", away_st.get("over15_rate", 0.5))
    if away_o15 < 0.48:
        return f"Away OVER1.5 rate (away) {away_o15*100:.0f}% < 48%"

    # GATE 5 — Home team must actually SCORE (not just concede)
    home_scored_home = home_st.get("home_avg_scored", home_st["avg_scored"])
    if home_scored_home < 0.95:
        return f"Home avg scored (home) {home_scored_home:.2f} < 0.95"

    # GATE 6 — Away team must be able to score away
    away_scored_away = away_st.get("away_avg_scored", away_st["avg_scored"])
    if away_scored_away < 0.65:
        return f"Away avg scored (away) {away_scored_away:.2f} < 0.65"

    # GATE 7 — Home team not a bunker (CS rate at home ≤ 40%)
    home_cs = home_st.get("home_cs_rate", home_st.get("cs_rate", 0.3))
    if home_cs > 0.40:
        return f"Home CS rate (home) {home_cs*100:.0f}% > 40% — too defensive"

    # GATE 8 — H2H history: if available and hostile to OVER_15, reject
    if h2h and h2h.get("count", 0) >= 3:
        if h2h.get("over15", 0.5) < 0.44:
            return f"H2H({h2h['count']}g) OVER1.5={h2h['over15']*100:.0f}% < 44%"

    return None   # ✅ all gates passed


# ═══════════════════════════════════════════════════════════════════════
#  CONFIDENCE ENGINES — per bet type (uses adaptive weights)
# ═══════════════════════════════════════════════════════════════════════

def _xg(home_st, away_st):
    xg_h = 0.55 * home_st["home_avg_scored"] + 0.45 * away_st["away_avg_conceded"]
    xg_a = 0.55 * away_st["away_avg_scored"] + 0.45 * home_st["home_avg_conceded"]
    return max(0.05, xg_h), max(0.05, xg_a)


def compute_over_confidence(
    home_st: Dict, away_st: Dict, line: float,
    h2h: Optional[Dict], bet_type: str
) -> Tuple[float, Dict[str, float], str]:
    """Returns (confidence%, factor_values_dict, reasoning)."""
    xg_h, xg_a = _xg(home_st, away_st)
    total_xg = xg_h + xg_a

    # Factor: Poisson
    pois_p = poisson_over_line(xg_h, xg_a, line)

    # Factor: Historical rate — VENUE-SPLIT (home team's home rate vs away team's away rate)
    _home_rate_key = {0.5: "home_over05_rate", 1.5: "home_over15_rate", 2.5: "home_over25_rate"}.get(line, "home_over25_rate")
    _away_rate_key = {0.5: "away_over05_rate", 1.5: "away_over15_rate", 2.5: "away_over25_rate"}.get(line, "away_over25_rate")
    _fallback_key  = {0.5: "over05_rate",      1.5: "over15_rate",      2.5: "over25_rate"}.get(line, "over25_rate")
    hist_combined = (
        home_st.get(_home_rate_key, home_st.get(_fallback_key, 0.5)) * 0.5 +
        away_st.get(_away_rate_key, away_st.get(_fallback_key, 0.5)) * 0.5
    )

    # Factor: xG normalised (higher line = higher scale)
    xg_min = {0.5: 0.3, 1.5: 0.8, 2.5: 1.5}.get(line, 1.5)
    xg_max = {0.5: 2.0, 1.5: 3.5, 2.5: 5.0}.get(line, 5.0)
    xg_norm = max(0.0, min(1.0, (total_xg - xg_min) / (xg_max - xg_min)))

    # Factor: BTTS
    btts_combined = (home_st["home_btts_rate"] + away_st["away_btts_rate"]) / 2

    # Factor: Form momentum
    form_combined = (home_st["form_score"] + away_st["form_score"]) / 2

    # Factor: Streak
    streak_key = {0.5: "streak_over05", 1.5: "streak_over15", 2.5: "streak_over25"}.get(line, "streak_over25")
    streak_h   = min(1.0, home_st.get(streak_key, 0) / 5.0)
    streak_a   = min(1.0, away_st.get(streak_key, 0) / 5.0)
    streak_val = (streak_h + streak_a) / 2

    # Factor: H2H
    h2h_key = {0.5: "over05", 1.5: "over15", 2.5: "over25"}.get(line, "over25")
    h2h_val = h2h[h2h_key] if h2h else hist_combined

    factors = {
        "poisson_p":  pois_p,
        "hist_rate":  hist_combined,
        "xg_norm":    xg_norm,
        "form":       form_combined,
        "btts":       btts_combined,
        "streak":     streak_val,
        "h2h":        h2h_val,
    }

    weights = get_weights(bet_type)
    confidence = sum(factors.get(k, 0.5) * w for k, w in weights.items()) * 100
    confidence = max(0.0, min(99.9, confidence))

    reasoning = (
        f"Poisson P(OVER {line}): {pois_p*100:.1f}% · xG {xg_h:.2f}+{xg_a:.2f}={total_xg:.2f} · "
        f"Hist OVER {line}: {hist_combined*100:.0f}% · BTTS: {btts_combined*100:.0f}%"
    )
    if home_st.get(streak_key, 0) >= 3:
        reasoning += f" · Home {home_st[streak_key]}-game OVER streak 🔥"
    if away_st.get(streak_key, 0) >= 3:
        reasoning += f" · Away {away_st[streak_key]}-game OVER streak 🔥"
    if h2h:
        reasoning += f" · H2H({h2h['count']}g) OVER {line}: {h2h[h2h_key]*100:.0f}%"

    return round(confidence, 1), factors, reasoning


def compute_btts_confidence(
    home_st: Dict, away_st: Dict, h2h: Optional[Dict]
) -> Tuple[float, Dict[str, float], str]:
    xg_h, xg_a = _xg(home_st, away_st)

    pois_btts   = poisson_btts(xg_h, xg_a)
    hist_btts   = (home_st["home_btts_rate"] + away_st["away_btts_rate"]) / 2
    xg_balance  = min(xg_h, xg_a) / max(xg_h, xg_a) if max(xg_h, xg_a) > 0 else 0.5
    form_comb   = (home_st["form_score"] + away_st["form_score"]) / 2
    h2h_btts    = h2h["btts"] if h2h else hist_btts
    streak_btts = min(1.0, (home_st.get("streak_btts", 0) + away_st.get("streak_btts", 0)) / 6.0)

    factors = {
        "poisson_btts": pois_btts,
        "hist_btts":    hist_btts,
        "xg_balance":   xg_balance,
        "form":         form_comb,
        "h2h":          h2h_btts,
        "streak":       streak_btts,
    }

    weights = get_weights("BTTS_YES")
    confidence = sum(factors.get(k, 0.5) * w for k, w in weights.items()) * 100
    confidence = max(0.0, min(99.9, confidence))

    reasoning = (
        f"Poisson BTTS: {pois_btts*100:.1f}% · Hist BTTS: {hist_btts*100:.0f}% · "
        f"xG balance: {xg_balance:.2f} · xG {xg_h:.2f} vs {xg_a:.2f}"
    )
    if h2h:
        reasoning += f" · H2H BTTS: {h2h['btts']*100:.0f}%"

    return round(confidence, 1), factors, reasoning


def compute_result_confidence(
    home_st: Dict, away_st: Dict, h2h: Optional[Dict], side: str
) -> Tuple[float, Dict[str, float], str]:
    xg_h, xg_a = _xg(home_st, away_st)

    if side == "HOME":
        pois_p    = poisson_home_win(xg_h, xg_a)
        hist_rate = home_st["wins_rate"] * 0.6 + (1 - away_st["wins_rate"]) * 0.4
        form_diff = max(0.0, min(1.0, 0.5 + (home_st["form_score"] - away_st["form_score"]) / 2))
        xg_diff   = max(0.0, min(1.0, (xg_h - xg_a + 3) / 6))
        h2h_val   = h2h["home_w"] if h2h else hist_rate
        bt        = "HOME_WIN"
    else:
        pois_p    = poisson_away_win(xg_h, xg_a)
        hist_rate = away_st["wins_rate"] * 0.6 + (1 - home_st["wins_rate"]) * 0.4
        form_diff = max(0.0, min(1.0, 0.5 + (away_st["form_score"] - home_st["form_score"]) / 2))
        xg_diff   = max(0.0, min(1.0, (xg_a - xg_h + 3) / 6))
        h2h_val   = h2h["away_w"] if h2h else hist_rate
        bt        = "AWAY_WIN"

    factors = {
        f"poisson_{'hw' if side=='HOME' else 'aw'}": pois_p,
        f"hist_{'hw' if side=='HOME' else 'aw'}":    hist_rate,
        "form_diff": form_diff,
        "xg_diff":   xg_diff,
        "h2h":       h2h_val,
    }

    weights = get_weights(bt)
    confidence = sum(factors.get(k, 0.5) * w for k, w in weights.items()) * 100
    confidence = max(0.0, min(99.9, confidence))

    dom_team = home_st if side == "HOME" else away_st
    team_label = "Home" if side == "HOME" else "Away"
    reasoning = (
        f"Poisson {team_label} Win: {pois_p*100:.1f}% · "
        f"Hist Win Rate: {hist_rate*100:.0f}% · "
        f"xG {xg_h:.2f} vs {xg_a:.2f} · Form {team_label}: {dom_team['form_score']:.2f}"
    )
    if h2h:
        hw_key = "home_w" if side == "HOME" else "away_w"
        reasoning += f" · H2H Win: {h2h[hw_key]*100:.0f}%"

    return round(confidence, 1), factors, reasoning


# ═══════════════════════════════════════════════════════════════════════
#  ZEUS MULTI-BET SCANNER v3.0
# ═══════════════════════════════════════════════════════════════════════

def get_card_tier(conf: float, bet_type: str) -> Tuple[str, str]:
    if bet_type in ("BTTS_YES",):
        if conf >= 80: return "elite", "🎯 ELITE BTTS"
        if conf >= 70: return "btts",  "🎯 BTTS LOCK"
        return "btts", "🎯 BTTS"
    if bet_type in ("HOME_WIN", "AWAY_WIN"):
        if conf >= 82: return "elite", f"{'🏠' if bet_type=='HOME_WIN' else '✈️'} ELITE"
        if conf >= 74: return "result", f"{'🏠' if bet_type=='HOME_WIN' else '✈️'} STRONG"
        return "result","RESULT"
    # Goals bets
    if conf >= 80: return "elite",  "🔥 ELITE"
    if conf >= 70: return "strong", "⚡ STRONG"
    return "strong", "✅ CONFIDENT"


@st.cache_data(ttl=300, show_spinner=False)
def scan_all_leagues() -> Tuple[List[Dict], int, int, int]:
    candidates: List[Dict] = []
    leagues_hit = games_eval = data_pts = 0

    for league_id, league_name, flag in LEAGUES:
        events = fetch_scoreboard(league_id)
        if not events:
            continue

        window_games = [
            e for e in events
            if not e.get("completed", False) and in_window(e.get("date", ""))
        ]
        if not window_games:
            continue

        leagues_hit += 1

        for ev in window_games:
            home_sched = fetch_team_schedule(league_id, ev["home_id"], ev["home_name"])
            away_sched = fetch_team_schedule(league_id, ev["away_id"], ev["away_name"])
            data_pts  += len(home_sched) + len(away_sched)

            home_st = team_stats(home_sched, ev["home_name"])
            away_st = team_stats(away_sched, ev["away_name"])
            if home_st is None or away_st is None:
                continue

            games_eval += 1
            h2h = get_h2h_stats(home_sched, away_sched, ev["home_name"], ev["away_name"])
            xg_h, xg_a = _xg(home_st, away_st)
            total_xg    = round(xg_h + xg_a, 2)

            base = {
                "match":       f"{ev['home_name']} vs {ev['away_name']}",
                "home":        ev["home_name"],
                "away":        ev["away_name"],
                "league":      f"{flag} {league_name}",
                "league_id":   league_id,
                "kickoff_utc": ev["date"],
                "kickoff_cat": to_cat(ev["date"]),
                "mins_away":   minutes_to_kickoff(ev["date"]),
                "xg_total":    total_xg,
                "xg_home":     round(xg_h, 2),
                "xg_away":     round(xg_a, 2),
                "home_n":      home_st["n"],
                "away_n":      away_st["n"],
                "home_form":   home_st["form_score"],
                "away_form":   away_st["form_score"],
                "home_btts":   round(home_st["home_btts_rate"] * 100),
                "away_btts":   round(away_st["away_btts_rate"] * 100),
                "h2h_count":   h2h["count"] if h2h else 0,
            }

            # ── Evaluate each bet type ─────────────────────────────
            for bet_type, bt_meta in BET_TYPES.items():
                gate = bt_meta["gate"]

                if bet_type in ("OVER_05", "OVER_15", "OVER_25"):
                    line = bt_meta["line"]

                    # ── OVER_15 BULLETPROOF PRE-FILTER (8 hard gates) ──
                    if bet_type == "OVER_15":
                        rejection = prefilter_over15(home_st, away_st, xg_h, xg_a, h2h)
                        if rejection:
                            continue   # silently discarded — failed a hard gate

                    conf, factors, reasoning = compute_over_confidence(
                        home_st, away_st, line, h2h, bet_type
                    )
                    pois_p = poisson_over_line(xg_h, xg_a, line)
                    over_rate = (
                        home_st["over05_rate"] if line == 0.5 else
                        home_st["over15_rate"] if line == 1.5 else
                        home_st["over25_rate"]
                    )
                    extra = {
                        "poisson_p":  round(pois_p, 4),
                        "over_rate":  round(over_rate * 100),
                        "streak_val": home_st.get(
                            "streak_over05" if line==0.5 else
                            "streak_over15" if line==1.5 else "streak_over25", 0
                        ),
                    }

                elif bet_type == "BTTS_YES":
                    conf, factors, reasoning = compute_btts_confidence(home_st, away_st, h2h)
                    pois_p = poisson_btts(xg_h, xg_a)
                    extra = {
                        "poisson_p":  round(pois_p, 4),
                        "btts_hist":  round((home_st["home_btts_rate"] + away_st["away_btts_rate"]) / 2 * 100),
                    }

                elif bet_type in ("HOME_WIN", "AWAY_WIN"):
                    side = "HOME" if bet_type == "HOME_WIN" else "AWAY"
                    conf, factors, reasoning = compute_result_confidence(
                        home_st, away_st, h2h, side
                    )
                    pois_p = (poisson_home_win(xg_h, xg_a)
                              if side == "HOME" else poisson_away_win(xg_h, xg_a))
                    extra = {
                        "poisson_p":  round(pois_p, 4),
                        "win_hist":   round((home_st["wins_rate"] if side == "HOME"
                                             else away_st["wins_rate"]) * 100),
                    }

                else:
                    continue

                if conf < gate:
                    continue

                tier, tier_label = get_card_tier(conf, bet_type)

                candidates.append({
                    **base,
                    "bet_type":    bet_type,
                    "bet":         f"{bt_meta['emoji']} {bt_meta['label']}",
                    "confidence":  conf,
                    "tier":        tier,
                    "tier_label":  tier_label,
                    "reasoning":   reasoning,
                    "factors":     factors,
                    **extra,
                })

    # ── Smart deduplication ────────────────────────────────────────────
    # Rule: one pick per match PER bet-category bucket
    # Bucket A: goals lines (OVER_05, OVER_15, OVER_25) → best 1 per match
    # Bucket B: BTTS_YES   → best 1 per match (separate from A)
    # Bucket C: 1X2        → best 1 per match (separate from A/B)
    # This lets an OVER_15 + BTTS combo appear from same match (they're
    # independent bets) but prevents OVER_05 + OVER_15 stacking.
    BUCKET = {
        "OVER_05": "goals", "OVER_15": "goals", "OVER_25": "goals",
        "BTTS_YES": "btts",
        "HOME_WIN": "result", "AWAY_WIN": "result",
    }
    candidates.sort(key=lambda x: x["confidence"], reverse=True)
    seen_match_bucket: Dict[str, set] = {}
    top_picks: List[Dict] = []
    for c in candidates:
        mkey   = c["match"]
        bucket = BUCKET.get(c["bet_type"], "other")
        used   = seen_match_bucket.setdefault(mkey, set())
        if bucket in used:
            continue
        used.add(bucket)
        top_picks.append(c)
        if len(top_picks) >= TOP_N:
            break

    for i, p in enumerate(top_picks, 1):
        p["rank"] = i

    return top_picks, leagues_hit, games_eval, data_pts


# ═══════════════════════════════════════════════════════════════════════
#  AUTO-GRADER + ADAPTIVE LEARNER
# ═══════════════════════════════════════════════════════════════════════

def grade_and_learn() -> int:
    """
    1. Grade all pending picks against real ESPN scoreboard results.
    2. For each newly graded pick, run adaptive weight update.
    Returns count of newly graded picks.
    """
    conn = get_db()
    try:
        pending = conn.execute(
            "SELECT id, match, league_id, kickoff, bet_type, factors_json FROM picks_log WHERE result='pending'"
        ).fetchall()
    except Exception:
        return 0

    updated = 0
    for row_id, match, league_id, kickoff, bet_type, factors_json_str in pending:
        ko = parse_utc(kickoff)
        if not ko or (now_utc() - ko).total_seconds() < 6000:
            continue
        if not league_id:
            continue

        parts = match.split(" vs ")
        if len(parts) != 2:
            continue
        home_name, away_name = parts[0].strip(), parts[1].strip()

        date_str = ko.strftime("%Y%m%d")
        data = safe_get(f"{ESPN_SOCCER}/{league_id}/scoreboard", params={"dates": date_str})
        if not data:
            continue

        for ev in data.get("events", []):
            comps = ev.get("competitions", [])
            if not comps:
                continue
            comp = comps[0]
            if not comp.get("status", {}).get("type", {}).get("completed", False):
                continue
            competitors = comp.get("competitors", [])
            if len(competitors) < 2:
                continue
            names = {c.get("team", {}).get("displayName", "") for c in competitors}
            if home_name not in names and away_name not in names:
                continue

            home_c = next((c for c in competitors if c.get("homeAway") == "home"), competitors[0])
            away_c = next((c for c in competitors if c.get("homeAway") == "away"), competitors[1])
            hs  = _parse_score(home_c.get("score"))
            as_ = _parse_score(away_c.get("score"))
            tot = hs + as_

            # Grade per bet type
            result = "LOST"
            if not bet_type or bet_type == "OVER_25":
                result = "WON" if tot > 2.5 else "LOST"
            elif bet_type == "OVER_05":
                result = "WON" if tot > 0.5 else "LOST"
            elif bet_type == "OVER_15":
                result = "WON" if tot > 1.5 else "LOST"
            elif bet_type == "BTTS_YES":
                result = "WON" if hs > 0 and as_ > 0 else "LOST"
            elif bet_type == "HOME_WIN":
                result = "WON" if hs > as_ else "LOST"
            elif bet_type == "AWAY_WIN":
                result = "WON" if as_ > hs else "LOST"

            conn.execute(
                "UPDATE picks_log SET result=?,home_score=?,away_score=? WHERE id=?",
                (result, hs, as_, row_id)
            )
            updated += 1

            # ── Adaptive learning ─────────────────────────────────
            try:
                factors = json.loads(factors_json_str or "{}")
                if factors and bet_type:
                    update_weights(bet_type, factors, won=(result == "WON"))
            except Exception:
                pass
            break

    if updated:
        conn.commit()
    return updated


# ═══════════════════════════════════════════════════════════════════════
#  COUNTDOWN HTML
# ═══════════════════════════════════════════════════════════════════════

def countdown_html(kickoff_utc: str, pick_id: str) -> str:
    return f"""
<div id="cd_{pick_id}" class="countdown" style="color:#39ff14;font-size:.85rem;letter-spacing:2px;">
  ⏱ Calculating...
</div>
<script>
(function(){{
  var target = new Date("{kickoff_utc}");
  var el = document.getElementById("cd_{pick_id}");
  function tick(){{
    var now = new Date(), diff = target - now;
    if(diff<=0){{ el.innerHTML="🔴 LIVE NOW"; el.style.color="#ff1744"; return; }}
    var h=Math.floor(diff/3600000), m=Math.floor((diff%3600000)/60000), s=Math.floor((diff%60000)/1000);
    var parts=[]; if(h>0) parts.push(h+"h"); parts.push(("0"+m).slice(-2)+"m"); parts.push(("0"+s).slice(-2)+"s");
    el.innerHTML="⏱ KICKOFF IN "+parts.join(" ");
  }}
  tick(); setInterval(tick,1000);
}})();
</script>
"""


# ═══════════════════════════════════════════════════════════════════════
#  PICK CARD RENDERER v3.0
# ═══════════════════════════════════════════════════════════════════════

def _form_label(score: float) -> str:
    if score >= 0.65: return "🔥 HOT"
    if score <= 0.35: return "❄️ COLD"
    return "➡️ STABLE"


def render_pick_card(pick: Dict):
    tier      = pick["tier"]
    conf      = pick["confidence"]
    bet_type  = pick["bet_type"]
    bt_meta   = BET_TYPES.get(bet_type, BET_TYPES["OVER_25"])
    pick_id   = hashlib.md5(f"{pick['match']}{bet_type}".encode()).hexdigest()[:6]
    bar_w     = min(99, int(conf))
    pois_pct  = pick.get("poisson_p", 0) * 100

    # Bet label CSS class
    bet_css   = f"bet-{bt_meta['css']}"

    # Card tier CSS
    card_css  = f"pick-card {tier}"

    h2h_html  = ""
    if pick.get("h2h_count", 0) > 0 and "h2h" in pick.get("factors", {}):
        h2h_html = f'<span class="pill pill-h2h">H2H({pick["h2h_count"]}g)</span>'

    # Streak pill
    streak_key = {"OVER_05":"streak_over05","OVER_15":"streak_over15","OVER_25":"streak_over25","BTTS_YES":"streak_btts"}.get(bet_type,"")
    streak_html = ""
    if streak_key:
        pass  # streaks embedded in reasoning

    # Learn badge: show if weights have been updated
    conn = get_db()
    updates_row = conn.execute(
        "SELECT SUM(updates) FROM model_weights WHERE bet_type=?", (bet_type,)
    ).fetchone()
    total_updates = int(updates_row[0] or 0) if updates_row else 0
    learn_html = f'<span class="pill pill-learn">🧠 AI LEARNT {total_updates} PICKS</span>' if total_updates > 0 else ""

    card_html = f"""
<div class="{card_css}">
  <div class="rank-badge">#{pick['rank']}</div>
  <div class="card-league">{pick['league']}</div>
  <div class="card-teams">{pick['home']} <span class="card-vs">vs</span> {pick['away']}</div>
  <div class="card-bet {bet_css}">{pick['bet']}</div>

  <div class="conf-row">
    <span class="conf-pct {tier}">{conf:.1f}%</span>
    <span class="tier-chip {tier}">{pick['tier_label']}</span>
  </div>
  <div class="conf-track">
    <div class="conf-fill {tier}" style="width:{bar_w}%;"></div>
  </div>

  <div class="ai-grid">
    <div class="ai-factor">
      <span class="ai-factor-val cyan">{pois_pct:.1f}%</span>
      <div class="ai-factor-lbl">Poisson P</div>
    </div>
    <div class="ai-factor">
      <span class="ai-factor-val gold">{pick['xg_total']:.2f}</span>
      <div class="ai-factor-lbl">xG Total</div>
    </div>
    <div class="ai-factor">
      <span class="ai-factor-val">{pick['home_btts']:.0f}/{pick['away_btts']:.0f}%</span>
      <div class="ai-factor-lbl">BTTS%</div>
    </div>
    <div class="ai-factor">
      <span class="ai-factor-val">{_form_label(pick['home_form'])}</span>
      <div class="ai-factor-lbl">Home Form</div>
    </div>
    <div class="ai-factor">
      <span class="ai-factor-val">{_form_label(pick['away_form'])}</span>
      <div class="ai-factor-lbl">Away Form</div>
    </div>
    <div class="ai-factor">
      <span class="ai-factor-val purple">{pick['home_n']}+{pick['away_n']}</span>
      <div class="ai-factor-lbl">Games Data</div>
    </div>
  </div>

  <div class="pills-row">
    <span class="pill pill-time">{pick['kickoff_cat']}</span>
    <span class="pill pill-xg">xG: {pick['xg_home']:.2f}+{pick['xg_away']:.2f}</span>
    {h2h_html}
    {learn_html}
  </div>

  <div class="card-reason">{pick['reasoning']}</div>
</div>
"""
    st.markdown(card_html, unsafe_allow_html=True)
    # Countdown timer (use st.html as replacement for deprecated components.v1.html)
    try:
        st.html(countdown_html(pick["kickoff_utc"], pick_id))
    except Exception:
        try:
            import streamlit.components.v1 as components
            components.html(countdown_html(pick["kickoff_utc"], pick_id), height=28)
        except Exception:
            pass


# ═══════════════════════════════════════════════════════════════════════
#  MAIN APP
# ═══════════════════════════════════════════════════════════════════════

def main():
    # ── Restore weights from /tmp on container restart ─────────────────
    if "weights_restored" not in st.session_state:
        restored = restore_weights_from_file()
        st.session_state["weights_restored"] = True
        st.session_state["weights_from_file"] = restored

    # ── Auto-refresh every 60 seconds (fully automated) ───────────────
    try:
        from streamlit_autorefresh import st_autorefresh
        count = st_autorefresh(interval=60_000, key="zeus_v4_refresh")
    except ImportError:
        count = 0

    # ── Hero ──────────────────────────────────────────────────────────
    st.markdown("""
<div class="zeus-hero">
  <span class="zeus-logo">⚡ ZEUS</span>
  <div class="zeus-tagline">Neural Football Intelligence · Multi-Bet · Adaptive AI Learning</div>
  <div class="zeus-version">
    v4.0 ULTRA · OVER 0.5/1.5/2.5 · BTTS · Home/Away Win · 75+ Leagues · Real Adaptive Brain
  </div>
  <div class="zeus-bar"></div>
</div>
""", unsafe_allow_html=True)

    # ── Weights restore notification ──────────────────────────────────
    if st.session_state.get("weights_from_file"):
        st.toast("🧠 AI weights restored from previous session", icon="✅")

    # ── Auto-grade + learn on every refresh ───────────────────────────
    newly_graded = grade_and_learn()

    # ── Tabs ──────────────────────────────────────────────────────────
    tab_picks, tab_results, tab_brain, tab_about = st.tabs([
        "🎯 Top Picks",
        "🏆 Results",
        "🧠 AI Brain",
        "🌍 System",
    ])

    # ══════════════════════════════════════════════════════════════════
    #  TAB 1 — TOP PICKS
    # ══════════════════════════════════════════════════════════════════
    with tab_picks:
        now_cat = (now_utc() + CAT_OFFSET).strftime("%d %b %Y · %H:%M CAT")
        st.caption(
            f"🕐 {now_cat} &nbsp;·&nbsp; Scanning games in the next {WINDOW_HOURS}h "
            f"&nbsp;·&nbsp; Auto-refresh every 60s &nbsp;·&nbsp; Scan #{count or '—'}"
        )
        if newly_graded:
            st.toast(f"🧠 Zeus learned from {newly_graded} graded pick(s)!", icon="⚡")

        with st.spinner(""):
            st.markdown(
                '<div class="scan-line">⚡ ZEUS v4.0 ULTRA SCANNING 75+ LEAGUES — MULTI-BET INTELLIGENCE ⚡</div>',
                unsafe_allow_html=True
            )
            picks, leagues_hit, games_eval, data_pts = scan_all_leagues()
            for p in picks:
                save_pick(p)

        # Metrics
        elite_cnt  = sum(1 for p in picks if p["tier"] == "elite")
        goals_cnt  = sum(1 for p in picks if "OVER" in p.get("bet_type", ""))
        btts_cnt   = sum(1 for p in picks if p.get("bet_type") == "BTTS_YES")
        result_cnt = sum(1 for p in picks if p.get("bet_type") in ("HOME_WIN", "AWAY_WIN"))

        st.markdown(f"""
<div class="metrics-row">
  <div class="metric-box"><span class="metric-val">{len(picks)}</span><div class="metric-lbl">Picks Today</div></div>
  <div class="metric-box"><span class="metric-val gold">{elite_cnt}</span><div class="metric-lbl">🔥 Elite</div></div>
  <div class="metric-box"><span class="metric-val">{goals_cnt}</span><div class="metric-lbl">⚽ Goals</div></div>
  <div class="metric-box"><span class="metric-val purple">{btts_cnt}</span><div class="metric-lbl">🎯 BTTS</div></div>
  <div class="metric-box"><span class="metric-val cyan">{result_cnt}</span><div class="metric-lbl">🏠✈️ Result</div></div>
  <div class="metric-box"><span class="metric-val">{leagues_hit}</span><div class="metric-lbl">Leagues Hit</div></div>
  <div class="metric-box"><span class="metric-val">{games_eval}</span><div class="metric-lbl">Games Eval</div></div>
  <div class="metric-box"><span class="metric-val cyan">{data_pts:,}</span><div class="metric-lbl">Data Points</div></div>
</div>
""", unsafe_allow_html=True)

        st.markdown("---")

        if not picks:
            st.markdown(f"""
<div class="no-picks">
  <span class="no-picks-icon">⏳</span>
  No games meet Zeus's confidence thresholds in the next {WINDOW_HOURS} hours.<br>
  Zeus only shows picks with <strong>{int(BET_TYPES['OVER_05']['gate'])}%+ confidence</strong> for OVER 0.5 · 
  <strong>{int(BET_TYPES['OVER_15']['gate'])}%+</strong> for OVER 1.5 · <strong>{int(BET_TYPES['OVER_25']['gate'])}%+</strong> for OVER 2.5 · 
  <strong>{int(BET_TYPES['BTTS_YES']['gate'])}%+</strong> for BTTS · <strong>{int(BET_TYPES['HOME_WIN']['gate'])}%+</strong> for Match Result.<br>
  Continuously scanning — check back as fixtures enter the window.
</div>
""", unsafe_allow_html=True)
        else:
            cols = st.columns(3)
            cols[0].markdown(
                '<span style="font-family:Barlow Condensed;color:#ffb300;font-size:.85rem;">'
                '🔥 ELITE — Exceptional multi-model edge</span>', unsafe_allow_html=True)
            cols[1].markdown(
                '<span style="font-family:Barlow Condensed;color:#39ff14;font-size:.85rem;">'
                '⚡ STRONG — Clear statistical signal</span>', unsafe_allow_html=True)
            cols[2].markdown(
                '<span style="font-family:Barlow Condensed;color:#ea80fc;font-size:.85rem;">'
                '🎯 BTTS / ✈️ RESULT — Loophole bets (high confidence only)</span>',
                unsafe_allow_html=True)
            st.markdown("---")
            for pick in picks:
                render_pick_card(pick)

    # ══════════════════════════════════════════════════════════════════
    #  TAB 2 — RESULTS
    # ══════════════════════════════════════════════════════════════════
    with tab_results:
        st.subheader("🏆 Zeus Pick Results — Auto-Graded")
        if newly_graded:
            st.success(f"✅ {newly_graded} new pick(s) graded & learned from this refresh.")

        try:
            conn = get_db()
            rows = conn.execute("""
                SELECT match, league, bet, bet_type, xg_total, confidence,
                       kickoff, result, home_score, away_score, logged_at
                FROM picks_log ORDER BY logged_at DESC LIMIT 500
            """).fetchall()

            if not rows:
                st.info("No picks logged yet — visit 🎯 Top Picks to generate predictions.")
            else:
                df = pd.DataFrame(rows, columns=[
                    "Match","League","Bet","Bet Type","xG","Conf%",
                    "Kickoff UTC","Result","Home Score","Away Score","Logged"
                ])
                df["Conf%"] = df["Conf%"].apply(lambda x: f"{x:.1f}%")
                df["xG"]    = df["xG"].apply(lambda x: f"{x:.2f}")

                won   = df[df["Result"] == "WON"]
                lost  = df[df["Result"] == "LOST"]
                pend  = df[df["Result"] == "pending"]
                tot   = len(won) + len(lost)
                wr    = f"{len(won)/tot*100:.1f}%" if tot > 0 else "—"

                c1,c2,c3,c4,c5 = st.columns(5)
                c1.metric("✅ Won",       len(won))
                c2.metric("❌ Lost",      len(lost))
                c3.metric("⏳ Pending",   len(pend))
                c4.metric("Total Graded", tot)
                c5.metric("Win Rate",     wr)

                # Win rate per bet type
                if tot > 0:
                    st.markdown("**Win Rate by Bet Type**")
                    graded = df[df["Result"].isin(["WON","LOST"])]
                    for bt in BET_TYPES.keys():
                        bdf = graded[graded["Bet Type"] == bt]
                        if bdf.empty:
                            continue
                        bw  = len(bdf[bdf["Result"] == "WON"])
                        bwr = f"{bw/len(bdf)*100:.0f}%"
                        st.markdown(
                            f"**{BET_TYPES[bt]['emoji']} {BET_TYPES[bt]['label']}**: "
                            f"{bw}/{len(bdf)} won ({bwr})",
                            unsafe_allow_html=True
                        )

                st.divider()
                st.markdown("### ✅ Correct Picks")
                if won.empty:
                    st.info("No graded wins yet — picks auto-graded ~100 min after kickoff.")
                else:
                    for _, r in won.iterrows():
                        score_str = (f" | Score: {int(r['Home Score'])}-{int(r['Away Score'])}"
                                     if r['Home Score'] >= 0 else "")
                        st.markdown(
                            f"⚽ **{r['Match']}** · {r['League']} · **{r['Bet']}** · "
                            f"xG: {r['xG']} · Conf: **{r['Conf%']}**{score_str} · "
                            f"<span style='color:#39ff14;font-weight:700;'>WON ✅</span>",
                            unsafe_allow_html=True
                        )
                        st.divider()

                st.markdown("### ❌ Missed Picks")
                if lost.empty:
                    st.info("No missed picks yet.")
                else:
                    for _, r in lost.iterrows():
                        score_str = (f" | Score: {int(r['Home Score'])}-{int(r['Away Score'])}"
                                     if r['Home Score'] >= 0 else "")
                        st.markdown(
                            f"⚽ **{r['Match']}** · {r['League']} · **{r['Bet']}** · "
                            f"xG: {r['xG']} · Conf: **{r['Conf%']}**{score_str} · "
                            f"<span style='color:#ff1744;font-weight:700;'>MISSED ❌</span>",
                            unsafe_allow_html=True
                        )
                        st.divider()

                if not pend.empty:
                    with st.expander(f"⏳ Pending — {len(pend)} picks awaiting results"):
                        st.dataframe(
                            pend[["Match","League","Bet","Conf%","Kickoff UTC"]],
                            hide_index=True, width="stretch"
                        )
        except Exception as e:
            st.info(f"Results log unavailable: {e}")

    # ══════════════════════════════════════════════════════════════════
    #  TAB 3 — AI BRAIN (genuine adaptive intelligence)
    # ══════════════════════════════════════════════════════════════════
    with tab_brain:
        st.subheader("🧠 Zeus Adaptive Intelligence — Live Weight Tracker")

        # ── Persistence status banner ──────────────────────────────
        file_exists = os.path.exists(WEIGHTS_FILE)
        if file_exists:
            try:
                with open(WEIGHTS_FILE) as _f:
                    _meta = json.load(_f)
                saved_at  = _meta.get("saved_at", "unknown")[:19].replace("T", " ")
                total_upd = _meta.get("total_updates", 0)
                st.success(
                    f"✅ **Weights persisted** — last saved: `{saved_at} UTC` · "
                    f"`{total_upd}` total learning updates stored in `/tmp`"
                )
            except Exception:
                st.info("Weight file found but unreadable — will rebuild on next graded pick.")
        else:
            st.warning(
                "⚠️ No weight snapshot yet — weights live in SQLite only. "
                "They will persist across page refreshes but reset if the container restarts. "
                "Weights are automatically saved to `/tmp` after every graded pick."
            )

        # ── How the learning actually works ───────────────────────
        with st.expander("🔬 How Zeus Actually Learns (no fluff)"):
            st.markdown("""
**What changes after a LOST pick:**
- Each factor that was *bullish* (value > 0.5) on that pick gets its weight **decreased**
- Signal strength: `−1.0 × LEARNING_RATE × (factor_value − 0.5)`
- If a factor predicted the game would have goals but it ended 0-0, that factor's weight drops

**What changes after a WON pick:**
- Each bullish factor gets a small weight **increase**
- Signal strength: `+0.5 × LEARNING_RATE × (factor_value − 0.5)` (half as strong as punishment)
- Zeus learns MORE from mistakes than from success — aggressive error correction

**LEARNING_RATE = `0.018`** — each graded pick shifts weights by up to ±0.9%  
**Weights normalize** to sum to 1.0 after every update  
**Factor bounds**: no single factor can drop below 2% or exceed 70%  

**OVER_15 also has 8 hard pre-filters** that must ALL pass before confidence is even calculated:
`xG ≥ 1.85` · `Poisson P ≥ 67%` · `Home O1.5 rate(home) ≥ 52%` · `Away O1.5 rate(away) ≥ 48%`  
`Home avg scored ≥ 0.95` · `Away avg scored ≥ 0.65` · `Home CS rate ≤ 40%` · `H2H O1.5 ≥ 44%`
""")

        st.divider()

        # ── Live weight tables ─────────────────────────────────────
        try:
            conn = get_db()
            rows = conn.execute(
                "SELECT bet_type, factor, weight, wins, losses, updates FROM model_weights ORDER BY bet_type, weight DESC"
            ).fetchall()

            if rows:
                df_w = pd.DataFrame(rows, columns=["Bet Type", "Factor", "Weight", "Wins", "Losses", "Updates"])

                # Aggregate stats
                total_graded = int(df_w["Updates"].sum() // len(df_w["Factor"].unique()) if len(df_w) > 0 else 0)
                total_wins   = int(df_w.groupby("Bet Type")["Wins"].max().sum())
                total_losses = int(df_w.groupby("Bet Type")["Losses"].max().sum())
                win_rate     = f"{total_wins/(total_wins+total_losses)*100:.0f}%" if (total_wins+total_losses)>0 else "—"

                c1, c2, c3, c4 = st.columns(4)
                c1.metric("Graded Picks", total_wins + total_losses)
                c2.metric("Wins", total_wins, delta=None)
                c3.metric("Losses", total_losses, delta=None)
                c4.metric("Win Rate", win_rate)

                st.divider()
                st.markdown("### 📊 Current Factor Weights by Bet Type")

                for bt in BET_TYPES.keys():
                    bdf = df_w[df_w["Bet Type"] == bt].copy()
                    if bdf.empty:
                        continue
                    bt_wins   = int(bdf["Wins"].max())
                    bt_losses = int(bdf["Losses"].max())
                    bt_upd    = int(bdf["Updates"].sum())
                    bt_wr     = f"{bt_wins/(bt_wins+bt_losses)*100:.0f}%" if (bt_wins+bt_losses)>0 else "No data"

                    with st.expander(
                        f"{BET_TYPES[bt]['emoji']} {BET_TYPES[bt]['label']} — "
                        f"W{bt_wins}/L{bt_losses} ({bt_wr}) · {bt_upd} weight updates"
                    ):
                        bdf["Weight%"] = (bdf["Weight"] * 100).round(1).astype(str) + "%"
                        bdf["Drift"]   = bdf.apply(
                            lambda r: f"{'↑' if r['Wins']>r['Losses'] else '↓' if r['Losses']>r['Wins'] else '→'}",
                            axis=1
                        )
                        st.dataframe(
                            bdf[["Factor", "Weight%", "Wins", "Losses", "Updates", "Drift"]],
                            hide_index=True, use_container_width=True
                        )

                        # Weight bar chart
                        chart_df = bdf[["Factor", "Weight"]].copy()
                        chart_df["Weight"] = chart_df["Weight"].astype(float)
                        st.bar_chart(chart_df.set_index("Factor")["Weight"], height=160)
            else:
                st.info("No weight data yet — weights initialize and begin updating after first graded pick (~100 min after kickoff).")
        except Exception as e:
            st.warning(f"Weight data unavailable: {e}")

        st.divider()

        # ── Recent graded picks with outcome analysis ──────────────
        st.markdown("### 🎯 Recent Graded Picks — Outcome Analysis")
        try:
            conn = get_db()
            recent = conn.execute("""
                SELECT match, league, bet_type, confidence, result, home_score, away_score, kickoff
                FROM picks_log
                WHERE result IN ('WON','LOST')
                ORDER BY kickoff DESC LIMIT 20
            """).fetchall()

            if recent:
                for row in recent:
                    match, league, bet_type, conf, result, hs, as_, ko = row
                    icon    = "✅" if result == "WON" else "❌"
                    color   = "#39ff14" if result == "WON" else "#ff1744"
                    score   = f" {int(hs)}-{int(as_)}" if (hs is not None and hs >= 0) else ""
                    bt_lbl  = BET_TYPES.get(bet_type, {}).get("label", bet_type)
                    st.markdown(
                        f"{icon} **{match}** · {league} · **{bt_lbl}** · "
                        f"Conf: `{conf:.0f}%`{score} · "
                        f"<span style='color:{color};font-weight:700;'>{result}</span>",
                        unsafe_allow_html=True
                    )
            else:
                st.info("No graded picks yet — check back after today's games finish.")
        except Exception as e:
            st.info(f"Pick history unavailable: {e}")

        st.divider()

        # ── Weight export / import ─────────────────────────────────
        st.markdown("### 💾 Weight Backup — Export / Import")
        st.caption(
            "Export your weights to keep them safe. Import to restore after a forced container reset."
        )

        col_exp, col_imp = st.columns(2)
        with col_exp:
            if os.path.exists(WEIGHTS_FILE):
                with open(WEIGHTS_FILE, "rb") as _wf:
                    st.download_button(
                        "⬇️ Export Weights JSON",
                        data=_wf,
                        file_name="zeus_weights_backup.json",
                        mime="application/json",
                        use_container_width=True,
                    )
            else:
                st.button("⬇️ Export Weights JSON", disabled=True, use_container_width=True)
                st.caption("No snapshot yet — will appear after first graded pick.")

        with col_imp:
            uploaded_weights = st.file_uploader(
                "⬆️ Import Weights JSON", type=["json"], label_visibility="collapsed"
            )
            if uploaded_weights:
                try:
                    payload = json.load(uploaded_weights)
                    if payload.get("version") != 4:
                        st.error("Wrong version — only v4 exports are compatible.")
                    else:
                        conn = get_db()
                        for bt, factors in payload.get("weights", {}).items():
                            for factor, vals in factors.items():
                                conn.execute(
                                    """UPDATE model_weights
                                       SET weight=?, wins=?, losses=?, updates=?
                                       WHERE bet_type=? AND factor=?""",
                                    (vals["weight"], vals["wins"],
                                     vals["losses"], vals["updates"], bt, factor)
                                )
                        conn.commit()
                        save_weights_to_file()
                        st.success("✅ Weights imported successfully — brain restored!")
                        st.rerun()
                except Exception as ex:
                    st.error(f"Import failed: {ex}")

        st.divider()
        st.markdown("**Learning Parameters**")
        st.markdown(f"- Learning rate: `{LEARNING_RATE}` (±{LEARNING_RATE*0.5:.4f} per win / ∓{LEARNING_RATE:.4f} per loss)")
        st.markdown("- Signal: `+0.5` for WON · `−1.0` for LOST (learn 2× harder from mistakes)")
        st.markdown("- Weights auto-normalized to sum to 1.0 after each update")
        st.markdown("- OVER_15 has **8 mandatory pre-filters** — confidence gate only runs after all pass")
        st.markdown(f"- Weight snapshot: `{WEIGHTS_FILE}` — auto-saved after every graded pick")

    # ══════════════════════════════════════════════════════════════════
    #  TAB 4 — SYSTEM INFO
    # ══════════════════════════════════════════════════════════════════
    with tab_about:
        st.subheader("🌍 Zeus Neural System v4.0 ULTRA — Architecture")

        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
**Prediction Engine — v4.0 ULTRA**

**Multi-Bet Coverage:**
- OVER 0.5 Goals (gate: 88%+) — near-certainty of ≥1 goal
- OVER 1.5 Goals (gate: **84%+** + 8 hard pre-filters) — bulletproof
- OVER 2.5 Goals (gate: 65%+) — strong case for open game
- BTTS (gate: 70%+) — both teams likely to score
- Home Win (gate: 74%+) — dominant home advantage
- Away Win (gate: 74%+) — dominant away team

**Statistical Models:**
- Bivariate Poisson Distribution (Dixon-Coles xG)
- Venue-split historical rates (home@home / away@away)
- Head-to-Head extraction (H2H in team schedules)
- Form momentum (last 5 vs full history)
- Streak detection (consecutive OVER / BTTS)
- **OVER_15: 8 mandatory hard gates before confidence**

**AI Brain — Genuinely Adaptive:**
- Learning rate: `0.018` (4.5× previous)
- Learns 2× harder from losses than wins
- Weights persisted to `/tmp` after every graded pick
- Export / Import weights JSON for cross-session backup
- Real-time W/L tracking per factor

**Data Sources:**
- ESPN Soccer API (primary, free, no key)
- TheSportsDB (supplement for thin leagues)
- 75+ leagues worldwide
""")
        with col2:
            st.markdown("**Bet Confidence Gates**")
            for bt, meta in BET_TYPES.items():
                st.markdown(f"**{meta['emoji']} {meta['label']}**: ≥ {meta['gate']}%")
            st.divider()
            st.markdown("**OVER Thresholds vs Base Rates**")
            st.markdown("OVER 0.5: ~75% base rate → Zeus shows ≥88% only")
            st.markdown("OVER 1.5: ~60% base rate → Zeus shows ≥84% only")
            st.markdown("OVER 2.5: ~50% base rate → Zeus shows ≥65% only")
            st.markdown("BTTS: ~50% base rate → Zeus shows ≥70% only")
            st.markdown("1X2: ~45%/27%/28% → Zeus shows ≥74% only")

        st.divider()
        st.subheader("75+ Leagues Monitored")
        league_data = []
        for lid, lname, flag in LEAGUES:
            region = lid.split(".")[0].upper()
            league_data.append({"Flag": flag, "League": lname, "Region": region, "ID": lid})
        st.dataframe(pd.DataFrame(league_data), hide_index=True, width="stretch")


if __name__ == "__main__":
    main()

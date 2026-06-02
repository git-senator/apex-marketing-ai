import streamlit as st
from dotenv import load_dotenv
from services.gemini import GeminiService

load_dotenv()

st.set_page_config(
    page_title="APEX — Elite Marketing AI",
    page_icon="◼",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:ital,wght@0,300;0,400;0,500;0,600;1,400&family=Orbitron:wght@600;700;900&display=swap');

/* ── Base ── */
html, body, .stApp {
    background:
        radial-gradient(ellipse at 15% 0%,   rgba(55,0,75,0.035) 0%, transparent 52%),
        radial-gradient(ellipse at 88% 100%,  rgba(0,15,65,0.04)  0%, transparent 48%),
        #080808 !important;
    color: #d8d8d8;
    font-family: 'JetBrains Mono', 'Courier New', monospace;
    font-size: 16px;
    line-height: 1.68;
}

#MainMenu, footer, header { visibility: hidden; }

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 3px; }
::-webkit-scrollbar-track { background: #080808; }
::-webkit-scrollbar-thumb {
    background: linear-gradient(to bottom, #700000, #2e0000);
    border-radius: 2px;
}
::-webkit-scrollbar-thumb:hover { background: #900000; }

/* ═══════════════════════════════════════════
   KEYFRAMES
═══════════════════════════════════════════ */

/* APEX neon fire — multi-layer glow cycling bright→dim with micro-flicker */
@keyframes apex-fire {
    0% {
        color: #ff2222;
        text-shadow:
            0 0 2px #fff,
            0 0 8px #ff8888,
            0 0 18px #ff2222,
            0 0 34px #dd0000,
            0 0 62px #aa0000,
            0 0 105px rgba(165,0,0,0.45);
    }
    15% {
        color: #ff1111;
        text-shadow:
            0 0 1px rgba(255,255,255,0.65),
            0 0 5px #ff5555,
            0 0 12px #ff1111,
            0 0 24px #cc0000,
            0 0 44px #880000,
            0 0 74px rgba(120,0,0,0.28);
    }
    30% {
        color: #ff2222;
        text-shadow:
            0 0 3px #fff,
            0 0 11px #ff9999,
            0 0 24px #ff3333,
            0 0 44px #ee0000,
            0 0 78px #bb0000,
            0 0 120px rgba(188,0,0,0.52),
            0 0 170px rgba(130,0,0,0.2);
    }
    50% {
        color: #ff2a2a;
        text-shadow:
            0 0 4px #fff,
            0 0 14px #ffaaaa,
            0 0 28px #ff4444,
            0 0 52px #ee0000,
            0 0 92px #cc0000,
            0 0 140px rgba(205,0,0,0.58),
            0 0 210px rgba(155,0,0,0.22);
    }
    70% {
        color: #ff1111;
        text-shadow:
            0 0 2px rgba(255,255,255,0.55),
            0 0 6px #ff4444,
            0 0 15px #ff1111,
            0 0 28px #cc0000,
            0 0 52px #880000,
            0 0 86px rgba(120,0,0,0.34);
    }
    85% {
        color: #ff2222;
        text-shadow:
            0 0 3px #fff,
            0 0 10px #ff7777,
            0 0 22px #ff2222,
            0 0 40px #dd0000,
            0 0 68px #aa0000,
            0 0 112px rgba(162,0,0,0.46);
    }
    100% {
        color: #ff2222;
        text-shadow:
            0 0 2px #fff,
            0 0 8px #ff8888,
            0 0 18px #ff2222,
            0 0 34px #dd0000,
            0 0 62px #aa0000,
            0 0 105px rgba(165,0,0,0.45);
    }
}

/* Subtle opacity flicker — irregular rhythm */
@keyframes apex-flicker {
    0%,  17%, 19%, 22%, 52%, 56%, 100% { opacity: 1; }
    18% { opacity: 0.88; }
    21% { opacity: 0.94; }
    54% { opacity: 0.85; }
    55% { opacity: 1; }
}

/* Page header fire — slightly softer version */
@keyframes header-fire {
    0%, 100% {
        text-shadow:
            0 0 3px rgba(255,255,255,0.22),
            0 0 10px rgba(255,40,40,0.72),
            0 0 26px rgba(220,0,0,0.42),
            0 0 52px rgba(180,0,0,0.2),
            0 0 95px rgba(120,0,0,0.09);
    }
    50% {
        text-shadow:
            0 0 5px rgba(255,255,255,0.42),
            0 0 20px rgba(255,55,55,1),
            0 0 44px rgba(232,0,0,0.62),
            0 0 86px rgba(192,0,0,0.32),
            0 0 150px rgba(142,0,0,0.15);
    }
}

@keyframes status-pulse {
    0%, 100% { opacity: 1;    box-shadow: 0 0 10px rgba(0,190,50,0.9); }
    50%       { opacity: 0.28; box-shadow: 0 0  3px rgba(0,190,50,0.2); }
}

@keyframes globe-spin {
    from { transform: rotate(0deg); }
    to   { transform: rotate(360deg); }
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg,
        #0e0009 0%,
        #0b0008 18%,
        #090909 50%,
        #080808 100%) !important;
    border-right: 1px solid rgba(90,0,0,0.35);
    box-shadow: inset -1px 0 40px rgba(70,0,25,0.04);
}
[data-testid="stSidebar"] * { font-family: 'JetBrains Mono', monospace; }
[data-testid="stSidebar"] > div:first-child { padding-top: 38px; }

/* ── Logo ── */
.apex-logo {
    font-family: 'Orbitron', monospace;
    font-size: 2.75rem;
    font-weight: 900;
    letter-spacing: 9px;
    line-height: 1;
    animation:
        apex-fire    4.2s ease-in-out infinite,
        apex-flicker 7s   linear       infinite;
}

.apex-sub {
    font-size: 0.65rem;
    color: #272727;
    letter-spacing: 7px;
    text-transform: uppercase;
    margin-top: 10px;
}

/* ── Status ── */
.status-line {
    display: flex;
    align-items: center;
    gap: 9px;
    font-size: 0.74rem;
    color: #00c040;
    letter-spacing: 3px;
    margin-top: 16px;
    text-shadow: 0 0 8px rgba(0,195,60,0.35);
}
.dot {
    width: 7px; height: 7px;
    background: #00c040;
    border-radius: 50%;
    flex-shrink: 0;
    box-shadow: 0 0 10px rgba(0,195,60,0.9);
    animation: status-pulse 2.5s ease-in-out infinite;
}

/* ── Divider ── */
.red-divider {
    border: none;
    height: 1px;
    background: linear-gradient(90deg,
        transparent 0%,
        rgba(55,0,0,0.7) 25%,
        rgba(38,0,0,0.5) 75%,
        transparent 100%);
    margin: 24px 0;
}

/* ── Section labels ── */
.section-label {
    font-size: 0.65rem;
    letter-spacing: 4.5px;
    color: #4a0000;
    text-transform: uppercase;
    margin: 0 0 12px 0;
    text-shadow: 0 0 14px rgba(130,0,0,0.25);
}

/* ── Capability card buttons ── */
[data-testid="stSidebar"] .stButton > button {
    background: linear-gradient(90deg, rgba(14,0,0,0.55) 0%, rgba(8,8,8,0.2) 100%) !important;
    color: #6a6a6a !important;
    border: 1px solid rgba(32,0,0,0.65) !important;
    border-left: 2px solid #300000 !important;
    border-radius: 3px !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.88rem !important;
    letter-spacing: 0.25px !important;
    padding: 11px 15px !important;
    text-align: left !important;
    width: 100% !important;
    margin: 2px 0 !important;
    transition: all 0.2s ease !important;
    box-shadow: none !important;
}
[data-testid="stSidebar"] .stButton > button:hover {
    background: linear-gradient(90deg, rgba(24,0,0,0.9) 0%, rgba(12,0,0,0.4) 100%) !important;
    color: #d8d8d8 !important;
    border-left: 2px solid #cc0000 !important;
    border-color: rgba(55,0,0,0.75) !important;
    box-shadow:
        -4px 0 16px rgba(210,0,0,0.38),
        0 0 22px rgba(140,0,0,0.07),
        inset 0 0 24px rgba(60,0,0,0.06) !important;
    transform: translateX(4px) !important;
}
[data-testid="stSidebar"] .stButton > button:active {
    transform: translateX(2px) !important;
    color: #ff2222 !important;
    border-left-color: #ff2222 !important;
    background: rgba(26,0,0,0.95) !important;
    box-shadow: -4px 0 20px rgba(255,0,0,0.45) !important;
}

/* ── Stat badge ── */
.stat-badge {
    display: inline-block;
    background: rgba(14,0,0,0.8);
    border: 1px solid rgba(36,0,0,0.8);
    border-radius: 3px;
    padding: 7px 16px;
    font-size: 0.72rem;
    color: #5e2a2a;
    letter-spacing: 3px;
}

/* ── Page header ── */
.page-header {
    font-family: 'Orbitron', monospace;
    font-size: 3.1rem;
    font-weight: 900;
    color: #ff2222;
    letter-spacing: 13px;
    margin: 14px 0 10px 0;
    animation: header-fire 5s ease-in-out infinite;
}

.page-tagline {
    font-size: 0.73rem;
    color: #3a3a3a;
    letter-spacing: 5px;
    margin-bottom: 42px;
    text-transform: uppercase;
}

/* ── Globe ── */
.globe-wrap {
    position: fixed;
    right: -40px;
    top: 50%;
    transform: translateY(-50%);
    width: 640px;
    height: 640px;
    pointer-events: none;
    z-index: 0;
    opacity: 0.14;
}
.globe-svg {
    width: 100%;
    height: 100%;
    animation: globe-spin 90s linear infinite;
    transform-origin: center center;
}

/* ── Welcome box — glass panel ── */
.welcome-box {
    border: 1px solid rgba(105,0,0,0.28);
    border-left: 3px solid rgba(130,0,0,0.7);
    background:
        linear-gradient(160deg, rgba(18,0,0,0.82) 0%, rgba(9,9,9,0.88) 100%);
    backdrop-filter: blur(8px);
    -webkit-backdrop-filter: blur(8px);
    border-radius: 6px;
    padding: 46px 54px;
    margin: 68px auto;
    max-width: 760px;
    box-shadow:
        0 0 0 1px rgba(100,0,0,0.08),
        0 28px 90px rgba(0,0,0,0.72),
        0 0 110px rgba(50,0,0,0.06),
        inset 0 1px 0 rgba(255,50,50,0.03);
    position: relative;
    z-index: 1;
}
.welcome-box h3 {
    font-family: 'Orbitron', monospace;
    color: #ff2222;
    text-shadow: 0 0 12px rgba(220,0,0,0.45), 0 0 30px rgba(160,0,0,0.18);
    font-size: 1.18rem;
    letter-spacing: 6px;
    margin: 0 0 18px 0;
    font-weight: 700;
}
.welcome-box p {
    color: #555;
    font-size: 0.96rem;
    margin: 0;
    line-height: 1.84;
}
.prompt-hints {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    margin-top: 28px;
}
.hint-chip {
    background: rgba(12,0,0,0.72);
    border: 1px solid rgba(42,0,0,0.75);
    border-radius: 3px;
    padding: 9px 16px;
    font-size: 0.74rem;
    color: #502020;
    letter-spacing: 0.3px;
    transition: all 0.2s ease;
    cursor: default;
}
.hint-chip:hover {
    border-color: rgba(105,0,0,0.65);
    color: #985050;
    background: rgba(18,0,0,0.8);
    box-shadow: 0 0 18px rgba(100,0,0,0.07);
}

/* ── Chat message rows ── */
[data-testid="stChatMessage"] {
    padding: 26px 8px !important;
    border-bottom: 1px solid rgba(18,18,18,0.9) !important;
    background: transparent !important;
    border-radius: 0 !important;
    position: relative;
    z-index: 1;
    transition: background 0.22s ease;
}
[data-testid="stChatMessage"]:last-child { border-bottom: none !important; }
[data-testid="stChatMessage"]:hover {
    background: rgba(12,0,0,0.22) !important;
}

/* Avatar containers — untouched */
[data-testid="stChatMessageAvatarUser"] {
    background: #130000 !important;
    border: 1px solid #3c0000 !important;
    border-radius: 6px !important;
    overflow: hidden !important;
    width: 38px !important; height: 38px !important; min-width: 38px !important;
    flex-shrink: 0 !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
}
[data-testid="stChatMessageAvatarAssistant"] {
    background: #08120a !important;
    border: 1px solid #143014 !important;
    border-radius: 6px !important;
    overflow: hidden !important;
    width: 38px !important; height: 38px !important; min-width: 38px !important;
    flex-shrink: 0 !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
}
[data-testid="stChatMessageAvatarUser"] img,
[data-testid="stChatMessageAvatarAssistant"] img {
    width: 100% !important; height: 100% !important;
    object-fit: cover !important; border-radius: 5px !important;
}
[data-testid="stChatMessageAvatarUser"] p,
[data-testid="stChatMessageAvatarAssistant"] p { display: none !important; }

/* Message content */
[data-testid="stChatMessageContent"] {
    padding-top: 4px !important;
    padding-left: 18px !important;
}

/* ── Markdown ── */
.stMarkdown p {
    margin: 0.52em 0;
    line-height: 1.88;
    font-size: 1.02rem;
    color: #cacaca;
}
.stMarkdown h1 {
    font-family: 'Orbitron', monospace;
    font-size: 1.2rem;
    font-weight: 700;
    color: #e81a1a;
    letter-spacing: 2.5px;
    margin: 1.5em 0 0.6em;
    padding-bottom: 9px;
    border-bottom: 1px solid rgba(100,0,0,0.28);
    text-shadow: 0 0 18px rgba(200,0,0,0.28);
}
.stMarkdown h2 {
    font-size: 1.06rem;
    font-weight: 600;
    color: #c43030;
    letter-spacing: 1.5px;
    margin: 1.3em 0 0.55em;
}
.stMarkdown h3 {
    font-size: 0.99rem;
    font-weight: 600;
    color: #b03030;
    margin: 1.1em 0 0.45em;
}
.stMarkdown code {
    background: rgba(16,0,0,0.8);
    border: 1px solid rgba(42,0,0,0.75);
    color: #e06060;
    padding: 3px 9px;
    border-radius: 3px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.93rem;
}
.stMarkdown pre {
    background: rgba(9,0,0,0.9) !important;
    border: 1px solid rgba(35,0,0,0.75);
    border-left: 3px solid #560000;
    border-radius: 4px;
    padding: 22px 24px !important;
    margin: 18px 0 !important;
    overflow-x: auto;
    box-shadow: inset 0 0 36px rgba(28,0,0,0.28);
}
.stMarkdown pre code {
    background: transparent !important; border: none !important;
    padding: 0 !important; color: #cc7777 !important; font-size: 0.93rem;
}
.stMarkdown ul, .stMarkdown ol { padding-left: 1.65em; margin: 0.75em 0; }
.stMarkdown li { margin: 8px 0; line-height: 1.84; color: #c2c2c2; font-size: 1.02rem; }
.stMarkdown strong { color: #e08080; font-weight: 600; }
.stMarkdown em { color: #9a9a9a; font-style: italic; }
.stMarkdown blockquote {
    border-left: 3px solid #540000;
    padding: 12px 0 12px 22px;
    margin: 16px 0;
    color: #636363;
    background: linear-gradient(90deg, rgba(14,0,0,0.5), transparent);
    border-radius: 0 4px 4px 0;
}
.stMarkdown hr {
    border: none; height: 1px;
    background: linear-gradient(90deg, transparent, rgba(80,0,0,0.4), transparent);
    margin: 22px 0;
}
.stMarkdown table { border-collapse: collapse; width: 100%; margin: 16px 0; font-size: 0.96rem; }
.stMarkdown th {
    background: rgba(14,0,0,0.8);
    border: 1px solid rgba(38,0,0,0.75);
    color: #cc4444;
    padding: 10px 18px;
    font-size: 0.78rem;
    letter-spacing: 1.5px;
    text-align: left;
}
.stMarkdown td {
    border: 1px solid rgba(24,0,0,0.65);
    padding: 9px 18px;
    color: #b4b4b4;
}
.stMarkdown tr:nth-child(even) td { background: rgba(10,0,0,0.35); }

/* ── Chat input ── */
[data-testid="stChatInputTextArea"] textarea {
    background: rgba(12,12,12,0.97) !important;
    border: 1px solid rgba(42,0,0,0.55) !important;
    border-radius: 5px !important;
    color: #d8d8d8 !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 1.02rem !important;
    caret-color: #cc0000;
    padding: 17px 22px !important;
    line-height: 1.68 !important;
    min-height: 58px !important;
    transition: border-color 0.25s, box-shadow 0.25s;
}
[data-testid="stChatInputTextArea"] textarea:focus {
    border-color: rgba(120,0,0,0.75) !important;
    box-shadow:
        0 0 0 1px rgba(100,0,0,0.55),
        0 0 26px rgba(90,0,0,0.1),
        0 0 50px rgba(40,0,55,0.04) !important;
    outline: none !important;
}
[data-testid="stChatInputTextArea"] textarea::placeholder {
    color: #2a2a2a !important;
    font-size: 0.94rem !important;
}

/* Submit */
[data-testid="stChatInputSubmitButton"] button {
    background: #540000 !important;
    border: 1px solid #6e0000 !important;
    border-radius: 5px !important;
    color: #ffaaaa !important;
    transition: all 0.22s;
}
[data-testid="stChatInputSubmitButton"] button:hover {
    background: #6e0000 !important;
    box-shadow:
        0 0 22px rgba(100,0,0,0.45),
        0 0 44px rgba(55,0,60,0.06) !important;
}

/* Bottom bar */
[data-testid="stBottom"] {
    background:
        linear-gradient(to top, #080808 65%, transparent),
        linear-gradient(to top, rgba(18,0,26,0.04) 0%, transparent 100%) !important;
    padding-top: 18px !important;
}
[data-testid="stChatInput"] {
    background: rgba(11,11,11,0.98) !important;
    border: 1px solid rgba(30,0,0,0.55) !important;
    border-radius: 6px !important;
    box-shadow:
        0 0 0 1px rgba(40,0,0,0.12),
        0 0 45px rgba(35,0,42,0.04) !important;
}

/* ── Alert ── */
.stAlert {
    background: rgba(12,0,0,0.9) !important;
    border: 1px solid #540000 !important;
    color: #cc5555 !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.92rem !important;
    border-radius: 4px !important;
    backdrop-filter: blur(4px) !important;
}
</style>
""", unsafe_allow_html=True)


# ── Avatars ───────────────────────────────────────────────────────────────────

USER_AVATAR = (
    "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 38 38'%3E"
    "%3Crect width='38' height='38' rx='6' fill='%23130000'/%3E"
    "%3Ccircle cx='19' cy='14' r='6' stroke='%23bb3333' stroke-width='1.5' fill='none'/%3E"
    "%3Cpath d='M7 34c0-6.627 5.373-12 12-12s12 5.373 12 12' stroke='%23bb3333' "
    "stroke-width='1.5' fill='none' stroke-linecap='round'/%3E%3C/svg%3E"
)

AI_AVATAR = (
    "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 38 38'%3E"
    "%3Crect width='38' height='38' rx='6' fill='%2308120a'/%3E"
    "%3Crect x='10' y='10' width='18' height='18' rx='3' stroke='%2340996a' stroke-width='1.5' fill='none'/%3E"
    "%3Ccircle cx='19' cy='19' r='3.5' stroke='%2340996a' stroke-width='1.5' fill='none'/%3E"
    "%3Cpath d='M19 10V7M19 31v-3M10 19H7M31 19h-3' stroke='%2340996a' stroke-width='1.5' stroke-linecap='round'/%3E"
    "%3Ccircle cx='19' cy='7' r='1.5' fill='%2340996a'/%3E"
    "%3Ccircle cx='19' cy='31' r='1.5' fill='%2340996a'/%3E"
    "%3Ccircle cx='7' cy='19' r='1.5' fill='%2340996a'/%3E"
    "%3Ccircle cx='31' cy='19' r='1.5' fill='%2340996a'/%3E"
    "%3C/svg%3E"
)

# ── Globe background ───────────────────────────────────────────────────────────

st.markdown("""
<div class="globe-wrap" aria-hidden="true">
  <svg class="globe-svg" xmlns="http://www.w3.org/2000/svg" viewBox="-130 -130 260 260">
    <defs>
      <radialGradient id="gGlow" cx="50%" cy="50%" r="50%">
        <stop offset="0%"   stop-color="#880000" stop-opacity="0.45"/>
        <stop offset="45%"  stop-color="#550000" stop-opacity="0.12"/>
        <stop offset="100%" stop-color="#220000" stop-opacity="0"/>
      </radialGradient>
    </defs>
    <circle cx="0" cy="0" r="112" fill="url(#gGlow)"/>
    <circle cx="0" cy="0" r="112" fill="none" stroke="#cc0000" stroke-width="1.2"/>
    <ellipse cx="0" cy="0"   rx="112" ry="26"  fill="none" stroke="#aa0000" stroke-width="1.0"/>
    <ellipse cx="0" cy="0"   rx="112" ry="54"  fill="none" stroke="#990000" stroke-width="0.85"/>
    <ellipse cx="0" cy="38"  rx="104" ry="20"  fill="none" stroke="#880000" stroke-width="0.75"/>
    <ellipse cx="0" cy="-38" rx="104" ry="20"  fill="none" stroke="#880000" stroke-width="0.75"/>
    <ellipse cx="0" cy="68"  rx="82"  ry="13"  fill="none" stroke="#770000" stroke-width="0.62"/>
    <ellipse cx="0" cy="-68" rx="82"  ry="13"  fill="none" stroke="#770000" stroke-width="0.62"/>
    <ellipse cx="0" cy="92"  rx="52"  ry="8"   fill="none" stroke="#660000" stroke-width="0.52"/>
    <ellipse cx="0" cy="-92" rx="52"  ry="8"   fill="none" stroke="#660000" stroke-width="0.52"/>
    <ellipse cx="0" cy="0" rx="26"  ry="112" fill="none" stroke="#aa0000" stroke-width="0.95"/>
    <ellipse cx="0" cy="0" rx="54"  ry="112" fill="none" stroke="#990000" stroke-width="0.8"/>
    <ellipse cx="0" cy="0" rx="26"  ry="112" fill="none" stroke="#880000" stroke-width="0.72" transform="rotate(45)"/>
    <ellipse cx="0" cy="0" rx="54"  ry="112" fill="none" stroke="#770000" stroke-width="0.6"  transform="rotate(60)"/>
    <ellipse cx="0" cy="0" rx="26"  ry="112" fill="none" stroke="#770000" stroke-width="0.6"  transform="rotate(-45)"/>
    <ellipse cx="0" cy="0" rx="54"  ry="112" fill="none" stroke="#660000" stroke-width="0.5"  transform="rotate(-60)"/>
    <ellipse cx="0" cy="0" rx="26"  ry="112" fill="none" stroke="#550000" stroke-width="0.46" transform="rotate(90)"/>
  </svg>
</div>
""", unsafe_allow_html=True)

# ── Session state ──────────────────────────────────────────────────────────────

if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = None

if "apex" not in st.session_state:
    try:
        st.session_state.apex = GeminiService()
    except ValueError as e:
        st.error(str(e))
        st.stop()


# ── Capability prompts ────────────────────────────────────────────────────────

CAPABILITY_PROMPTS = {
    "Growth Strategy": (
        "Build a complete growth strategy framework for a scaling company. "
        "Include the 3 highest-leverage growth levers, a prioritization model (ICE/RICE), "
        "channel diversification logic, and a concrete 90-day roadmap with milestones and KPIs."
    ),
    "Performance Marketing": (
        "Design a full-funnel performance marketing playbook. "
        "Cover channel mix strategy across Paid Social, SEM, and Programmatic, "
        "budget allocation by funnel stage, bidding strategy logic, "
        "top 5 ROAS optimization levers, and a weekly optimization cadence."
    ),
    "Brand Positioning": (
        "Create a brand positioning framework from zero. "
        "Include: market category definition, ICP archetype, competitive white space, "
        "core value proposition, messaging hierarchy (tagline → pillars → proof points), "
        "and brand voice guidelines with examples."
    ),
    "Conversion Optimization": (
        "Give me a systematic CRO framework. "
        "Cover: funnel audit methodology, top 10 highest-impact test hypotheses, "
        "A/B test prioritization criteria, landing page principles, "
        "and how to build a continuous experimentation culture at scale."
    ),
    "Go-to-Market": (
        "Design a go-to-market strategy for a new product launch. "
        "Include: ICP definition, positioning and messaging, channel selection matrix, "
        "sales motion recommendation (PLG vs SLG), "
        "launch sequencing (beta → early access → full launch), "
        "and 90-day success metrics."
    ),
    "Retention & LTV": (
        "Build a customer retention and LTV maximization system. "
        "Cover: cohort analysis framework, early churn signal detection, "
        "lifecycle messaging strategy, loyalty and expansion revenue tactics, "
        "NPS operationalization, and a customer health score model."
    ),
    "Revenue Operations": (
        "Design a RevOps framework that aligns marketing, sales, and CS. "
        "Include: funnel stage definitions and handoff SLAs, attribution model recommendation, "
        "RevOps tech stack blueprint, reporting cadence, "
        "and the top 5 revenue leakage points to fix immediately."
    ),
    "Demand Generation": (
        "Build a demand generation engine from zero to pipeline. "
        "Cover: content and SEO for organic demand, paid acquisition for inbound, "
        "event and partnership leverage, outbound SDR sequences, "
        "MQL-to-SQL conversion optimization, and how to hit a quarterly pipeline target."
    ),
}

# ── Sidebar ────────────────────────────────────────────────────────────────────

with st.sidebar:
    st.markdown('<div class="apex-logo">APEX</div>', unsafe_allow_html=True)
    st.markdown('<div class="apex-sub">Elite Marketing AI</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="status-line"><div class="dot"></div>SYSTEM ONLINE</div>',
        unsafe_allow_html=True,
    )

    st.markdown('<hr class="red-divider">', unsafe_allow_html=True)
    st.markdown('<div class="section-label">Quick Actions</div>', unsafe_allow_html=True)

    for cap, prompt in CAPABILITY_PROMPTS.items():
        if st.button(cap, key=f"cap_{cap}", use_container_width=True):
            st.session_state.pending_prompt = prompt
            st.rerun()

    st.markdown('<hr class="red-divider">', unsafe_allow_html=True)
    st.markdown('<div class="section-label">Session</div>', unsafe_allow_html=True)

    msg_count = len(st.session_state.messages)
    st.markdown(
        f'<div class="stat-badge">MESSAGES: {msg_count}</div>',
        unsafe_allow_html=True,
    )

    st.markdown("")
    if st.button("CLEAR SESSION", key="clear_session", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.markdown('<hr class="red-divider">', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-label" style="font-size:0.5rem;color:#1e1e1e">'
        "Powered by Gemini · APEX v2.0</div>",
        unsafe_allow_html=True,
    )


# ── Main ───────────────────────────────────────────────────────────────────────

st.markdown('<div class="page-header">APEX</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="page-tagline">ELITE MARKETING INTELLIGENCE · THINK CMO · MOVE FAST</div>',
    unsafe_allow_html=True,
)

if not st.session_state.messages:
    st.markdown("""
    <div class="welcome-box">
        <h3>READY TO DOMINATE.</h3>
        <p>Drop your marketing challenge. I'll give you a strategy worth $50K of consulting — in seconds.</p>
        <div class="prompt-hints">
            <span class="hint-chip">Growth strategy for B2B SaaS</span>
            <span class="hint-chip">Improve paid ads ROAS</span>
            <span class="hint-chip">Brand positioning framework</span>
            <span class="hint-chip">Reduce CAC by 30%</span>
            <span class="hint-chip">Launch campaign plan</span>
            <span class="hint-chip">Retention playbook</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

for msg in st.session_state.messages:
    avatar = USER_AVATAR if msg["role"] == "user" else AI_AVATAR
    with st.chat_message(msg["role"], avatar=avatar):
        st.markdown(msg["content"])


def _stream_response(messages: list) -> str:
    with st.chat_message("assistant", avatar=AI_AVATAR):
        placeholder = st.empty()
        full_response = ""
        try:
            for chunk in st.session_state.apex.stream(messages):
                full_response += chunk
                placeholder.markdown(full_response + "▌")
            placeholder.markdown(full_response)
        except Exception as e:
            full_response = f"**[ERROR]** {e}"
            placeholder.markdown(full_response)
    return full_response


if st.session_state.pending_prompt:
    active_prompt = st.session_state.pending_prompt
    st.session_state.pending_prompt = None
    st.session_state.messages.append({"role": "user", "content": active_prompt})
    with st.chat_message("user", avatar=USER_AVATAR):
        st.markdown(active_prompt)
    reply = _stream_response(st.session_state.messages)
    st.session_state.messages.append({"role": "assistant", "content": reply})

if prompt := st.chat_input("Enter your marketing challenge..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user", avatar=USER_AVATAR):
        st.markdown(prompt)
    reply = _stream_response(st.session_state.messages)
    st.session_state.messages.append({"role": "assistant", "content": reply})

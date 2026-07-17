from __future__ import annotations

import base64
from pathlib import Path

import streamlit as st


BASE_DIR = Path(__file__).resolve().parent
LEGACY_ASSET_DIR = BASE_DIR / "第一章" / "ziyuan"


def asset_path(filename: str) -> Path:
    root_file = BASE_DIR / filename
    if root_file.exists():
        return root_file
    return LEGACY_ASSET_DIR / filename


def asset(filename: str) -> str:
    return str(asset_path(filename))


def image_uri(filename: str) -> str:
    path = asset_path(filename)
    suffix = path.suffix.lower().lstrip(".")
    mime = "jpeg" if suffix in {"jpg", "jpeg"} else suffix
    data = base64.b64encode(path.read_bytes()).decode("utf-8")
    return f"data:image/{mime};base64,{data}"


st.set_page_config(
    page_title="华晨宇 · 火星演唱会",
    page_icon=asset("logo.png"),
    layout="wide",
    initial_sidebar_state="collapsed",
)

hero_img = image_uri("8.jpeg")
logo_img = image_uri("logo.png")
closing_img = image_uri("11.jpg")

st.markdown(
    f"""
<style>
    :root {{
        --text: #fff8f0;
        --muted: rgba(255, 248, 240, .72);
        --soft: rgba(255, 248, 240, .52);
        --line: rgba(255, 255, 255, .16);
        --orange: #ff7a2f;
        --rose: #ff4f81;
        --gold: #ffd089;
        --violet: #8f66ff;
    }}

    #MainMenu, header, footer {{ display: none; }}

    .stApp {{
        color: var(--text);
        background:
            radial-gradient(circle at 12% 12%, rgba(255, 79, 129, .28), transparent 27rem),
            radial-gradient(circle at 88% 8%, rgba(255, 122, 47, .26), transparent 28rem),
            radial-gradient(circle at 50% 78%, rgba(143, 102, 255, .20), transparent 34rem),
            linear-gradient(135deg, #08070b 0%, #15101a 48%, #070609 100%);
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC",
            "Microsoft YaHei", "Noto Sans SC", sans-serif;
    }}

    .block-container {{
        max-width: 1180px;
        padding-top: 2.3rem;
        padding-bottom: 4rem;
    }}

    .hero {{
        min-height: 620px;
        position: relative;
        overflow: hidden;
        border: 1px solid var(--line);
        border-radius: 34px;
        background:
            linear-gradient(90deg, rgba(9, 7, 12, .94) 0%, rgba(9, 7, 12, .68) 44%, rgba(9, 7, 12, .08) 100%),
            url("{hero_img}") center right / cover no-repeat;
        box-shadow: 0 28px 90px rgba(0, 0, 0, .42);
    }}

    .hero::after {{
        content: "";
        position: absolute;
        inset: auto -8% -35% -8%;
        height: 45%;
        background: radial-gradient(ellipse at center, rgba(255, 122, 47, .35), transparent 63%);
        filter: blur(22px);
    }}

    .hero-content {{
        position: relative;
        z-index: 1;
        width: min(620px, 92%);
        padding: 72px 56px;
    }}

    .eyebrow {{
        display: inline-flex;
        padding: .52rem .82rem;
        border: 1px solid rgba(255, 208, 137, .35);
        border-radius: 999px;
        color: var(--gold);
        background: rgba(255, 208, 137, .09);
        font-size: .82rem;
        letter-spacing: .16em;
    }}

    .logo-mark {{
        width: 72px;
        height: 72px;
        margin: 34px 0 18px;
        border-radius: 24px;
        background: rgba(255, 255, 255, .11) url("{logo_img}") center / 78% auto no-repeat;
        border: 1px solid rgba(255, 255, 255, .16);
        box-shadow: 0 18px 50px rgba(255, 79, 129, .16);
    }}

    .hero h1 {{
        margin: 0;
        font-size: clamp(3.4rem, 8vw, 7.2rem);
        line-height: .92;
        letter-spacing: -.07em;
        font-weight: 900;
    }}

    .hero h1 span {{
        display: block;
        width: max-content;
        max-width: 100%;
        background: linear-gradient(115deg, #fff7ea 0%, #ffd089 32%, #ff7a2f 64%, #ff4f81 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }}

    .hero p {{
        margin: 28px 0 0;
        max-width: 520px;
        color: var(--muted);
        font-size: 1.08rem;
        line-height: 1.9;
    }}

    .hero-actions {{
        display: flex;
        flex-wrap: wrap;
        gap: .8rem;
        margin-top: 34px;
    }}

    .pill {{
        padding: .78rem 1rem;
        border-radius: 999px;
        background: rgba(255, 255, 255, .10);
        border: 1px solid rgba(255, 255, 255, .17);
        color: var(--text);
        backdrop-filter: blur(14px);
        font-size: .94rem;
    }}

    .section {{ margin-top: 72px; }}
    .section-title {{ margin-bottom: 22px; }}
    .section-title .kicker {{
        color: var(--orange);
        letter-spacing: .18em;
        font-size: .78rem;
        text-transform: uppercase;
    }}

    .section-title h2 {{
        margin: 8px 0 0;
        font-size: clamp(2rem, 4vw, 3.6rem);
        letter-spacing: -.05em;
        line-height: 1.05;
    }}

    .section-title p {{
        margin: 14px 0 0;
        color: var(--muted);
        line-height: 1.9;
        max-width: 720px;
    }}

    .glass-card {{
        height: 100%;
        padding: 26px;
        border: 1px solid var(--line);
        border-radius: 28px;
        background: linear-gradient(145deg, rgba(255, 255, 255, .12), rgba(255, 255, 255, .055));
        box-shadow: 0 18px 56px rgba(0, 0, 0, .24);
    }}

    .glass-card h3 {{ margin: 0 0 12px; font-size: 1.35rem; }}
    .glass-card p {{ margin: 0; color: var(--muted); line-height: 1.85; }}

    .metric {{
        padding: 24px;
        border-radius: 28px;
        border: 1px solid var(--line);
        background: rgba(255, 255, 255, .075);
    }}

    .metric .num {{
        font-size: 2.4rem;
        font-weight: 850;
        line-height: 1;
        background: linear-gradient(115deg, var(--gold), var(--orange), var(--rose));
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }}

    .metric .label {{ margin-top: 9px; color: var(--muted); font-size: .94rem; }}

    .quote {{
        padding: 38px;
        border-radius: 32px;
        border: 1px solid rgba(255, 208, 137, .25);
        background:
            radial-gradient(circle at 0% 0%, rgba(255, 122, 47, .2), transparent 24rem),
            linear-gradient(145deg, rgba(255, 255, 255, .12), rgba(255, 255, 255, .05));
        font-size: clamp(1.35rem, 3vw, 2.35rem);
        line-height: 1.45;
        letter-spacing: -.03em;
        font-weight: 760;
    }}

    .quote small {{
        display: block;
        margin-top: 18px;
        color: var(--muted);
        font-size: .98rem;
        font-weight: 400;
        letter-spacing: 0;
    }}

    .gallery-note {{ color: var(--soft); font-size: .92rem; margin: -4px 0 20px; }}

    .stImage img {{
        border-radius: 26px;
        border: 1px solid rgba(255, 255, 255, .13);
        box-shadow: 0 18px 52px rgba(0, 0, 0, .3);
    }}

    .caption {{
        color: var(--soft);
        font-size: .86rem;
        margin-top: .45rem;
        text-align: center;
    }}

    .closing {{
        margin-top: 78px;
        padding: 46px;
        border-radius: 34px;
        text-align: center;
        border: 1px solid var(--line);
        background:
            linear-gradient(rgba(9, 7, 12, .72), rgba(9, 7, 12, .72)),
            url("{closing_img}") center / cover no-repeat;
    }}

    .closing h2 {{
        margin: 0;
        font-size: clamp(2rem, 4vw, 4rem);
        letter-spacing: -.05em;
    }}

    .closing p {{
        margin: 16px auto 0;
        max-width: 680px;
        color: var(--muted);
        line-height: 1.9;
    }}

    @media (max-width: 760px) {{
        .block-container {{ padding-left: 1rem; padding-right: 1rem; }}
        .hero {{ min-height: 620px; background-position: 58% center; }}
        .hero-content {{ padding: 44px 26px; }}
        .hero p {{ font-size: 1rem; }}
    }}
</style>
""",
    unsafe_allow_html=True,
)

st.markdown(
    """
<section class="hero">
    <div class="hero-content">
        <div class="eyebrow">MARS CONCERT · LIVE PLANET</div>
        <div class="logo-mark"></div>
        <h1><span>华晨宇</span><span>火星现场</span></h1>
        <p>
            这里不是一张普通的演唱会介绍页，而是一趟抵达火星的航行：
            声音、舞台、光、风和人群一起发热。华晨宇把个人表达放进巨大的现场，
            让每一次合唱都像星球之间的回声。
        </p>
        <div class="hero-actions">
            <div class="pill">音乐 · 自由 · 共振</div>
            <div class="pill">火星人集合地</div>
            <div class="pill">沉浸式舞台美学</div>
        </div>
    </div>
</section>
""",
    unsafe_allow_html=True,
)

st.markdown(
    """
<div class="section section-title">
    <div class="kicker">ABOUT THE PLANET</div>
    <h2>把演唱会做成一颗可以降落的星球</h2>
    <p>
        火星演唱会的迷人之处，不只在于歌单和灯光，而在于它有自己的秩序：
        热烈但不喧哗，浪漫但不甜腻，舞台巨大，情绪却始终贴近人心。
    </p>
</div>
""",
    unsafe_allow_html=True,
)

cards = [
    ("声音的锋利与柔软", "从爆发到低语，华晨宇的现场常常像一条能量曲线：先撕开空气，再把情绪稳稳接住。"),
    ("舞台不是背景", "灯光、屏幕、装置和服装共同叙事，让歌曲拥有画面，也让观众真的进入“火星”。"),
    ("火星人的双向奔赴", "这是一场歌手和听众一起完成的现场：每一次亮灯、合唱和应援，都是星球坐标。"),
]
for col, (title, text) in zip(st.columns(3), cards):
    with col:
        st.markdown(f'<div class="glass-card"><h3>{title}</h3><p>{text}</p></div>', unsafe_allow_html=True)

st.markdown('<div class="section"></div>', unsafe_allow_html=True)
metrics = [
    ("01", "一颗属于音乐的火星"),
    ("∞", "持续生长的现场宇宙"),
    ("360°", "舞美、影像与情绪包围"),
    ("LIVE", "比屏幕更滚烫的相遇"),
]
for col, (num, label) in zip(st.columns(4), metrics):
    with col:
        st.markdown(f'<div class="metric"><div class="num">{num}</div><div class="label">{label}</div></div>', unsafe_allow_html=True)

st.markdown(
    """
<div class="section">
    <div class="quote">
        “去火星，不是逃离地球；是带着真实的自己，去更辽阔的地方呼吸。”
        <small>献给每一个在现场抬头、亮灯、合唱的人。</small>
    </div>
</div>
""",
    unsafe_allow_html=True,
)

st.markdown(
    """
<div class="section section-title">
    <div class="kicker">VISUAL DIARY</div>
    <h2>现场碎片：光落下来，人群就成了星河</h2>
    <p class="gallery-note">以下图片来自本地素材文件夹，按横图与竖图重新编排，保留演唱会的呼吸感。</p>
</div>
""",
    unsafe_allow_html=True,
)

top_a, top_b = st.columns([1.18, 1])
with top_a:
    st.image(asset("7.jpg"), width="stretch")
    st.markdown('<div class="caption">舞台像一面发光的海，音乐从中央升起。</div>', unsafe_allow_html=True)
with top_b:
    st.image(asset("9.jpg"), width="stretch")
    st.markdown('<div class="caption">暗色、火光、呼吸，构成火星夜晚的底色。</div>', unsafe_allow_html=True)

for col, img, text in zip(st.columns(3), ["1.jpg", "4.jpg", "13.jpg"], ["抵达", "燃烧", "回望"]):
    with col:
        st.image(asset(img), width="stretch")
        st.markdown(f'<div class="caption">{text}</div>', unsafe_allow_html=True)

for col, img in zip(st.columns(4), ["2.jpg", "3.jpg", "5.jpg", "6.jpg"]):
    with col:
        st.image(asset(img), width="stretch")

for col, img in zip(st.columns(3), ["10.jpg", "12.jpg", "11.jpg"]):
    with col:
        st.image(asset(img), width="stretch")

st.markdown(
    """
<div class="section section-title">
    <div class="kicker">WHY IT MATTERS</div>
    <h2>它留下的不是“看过”，而是“我在场”</h2>
    <p>
        好的演唱会会让人记住某个瞬间：开场前的等待、灯海亮起的一秒、
        熟悉旋律出现时身体先于理智的反应。火星演唱会最珍贵的地方，
        正是在这些瞬间里，把一个人的音乐变成很多人的共同记忆。
    </p>
</div>
""",
    unsafe_allow_html=True,
)

story_left, story_right = st.columns([.92, 1.08])
with story_left:
    st.image(asset("logo.png"), width="stretch")
with story_right:
    st.markdown(
        """
<div class="glass-card">
    <h3>火星关键词</h3>
    <p>
        红色、风、星球、孤独、自由、合唱、抵达。它们不是装饰词，
        而是华晨宇现场里反复出现的情绪纹理。页面故意保留深色背景和暖色光源，
        让视觉更接近演唱会现场的温度。
    </p>
</div>
""",
        unsafe_allow_html=True,
    )

st.markdown(
    """
<div class="closing">
    <h2>下一站，继续去火星。</h2>
    <p>
        当灯光熄灭，歌声还会在耳边停留一会儿。那一会儿，就是火星演唱会真正的余温。
    </p>
</div>
""",
    unsafe_allow_html=True,
)

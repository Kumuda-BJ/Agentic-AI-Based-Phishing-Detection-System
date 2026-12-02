
import base64
import html
from pathlib import Path
from textwrap import dedent

import streamlit as st
from agent import run_agent


# =========================================================
# PAGE CONFIGURATION
# =========================================================
st.set_page_config(
    page_title="Agentic AI-Based Phishing URL Detection",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

BASE_DIR = Path(__file__).parent
IMAGE_PATH = BASE_DIR / "cyber_bg.png"
LOGO_PATH = BASE_DIR / "cyber_logo.png"


# =========================================================
# CSS
# =========================================================
st.markdown(dedent("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');

:root {
    --bg: #06111f;
    --panel: #0b1a2b;
    --border: #203b54;
    --text: #f1f7ff;
    --muted: #a9bfd8;
    --cyan: #39d8ef;
}

.stApp {
    background:
        radial-gradient(ellipse at 85% 15%,
            rgba(0, 130, 200, .12), transparent 38%),
        #06111f;
    color: var(--text);
    font-family: 'DM Sans', sans-serif;
}

[data-testid="stHeader"] {
    background: rgba(6, 17, 31, .96);
}

.block-container {
    max-width: 1320px;
    padding-top: 3.2rem !important;
    padding-bottom: 3rem !important;
}

/* Project heading */
.brand {
    display: flex;
    align-items: center;
    gap: 18px;
    margin-top: 18px;
    margin-bottom: 38px;
}

.brand-icon {
    width: 82px;
    height: 82px;
    flex: 0 0 82px;
    display: flex;
    align-items: center;
    justify-content: center;
    border: 1px solid #355675;
    border-radius: 17px;
    background: linear-gradient(145deg, #172d45, #0b192b);
    box-shadow: 0 0 24px rgba(0, 180, 255, .09);
    padding: 8px;
    overflow: hidden;
}

.brand-icon img {
    display: block;
    width: 100%;
    height: 100%;
    object-fit: contain;
    border-radius: 10px;
}

.brand-name {
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(20px, 2.35vw, 31px);
    font-weight: 700;
    line-height: 1.32;
    letter-spacing: -.5px;
    color: #f1f7ff;
}

.brand-accent {
    color: #39d8ef;
}

.brand-sub {
    color: #a6cce9;
    font-size: 11px;
    letter-spacing: 2.7px;
    line-height: 1.8;
    margin-top: 8px;
}

/* Hero section */
.hero-title {
    color: #f6f8ff;
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(32px, 3vw, 42px);
    font-weight: 700;
    line-height: 1.2;
    letter-spacing: -1px;
    margin: 0 0 18px 0;
}

.hero-title span {
    color: #39d8ef;
}

.hero-copy {
    color: #a9bfd8;
    font-size: 15px;
    line-height: 1.85;
    margin-bottom: 23px;
}

.pill {
    display: inline-flex;
    align-items: center;
    gap: 9px;
    border: 1px solid #2a5068;
    background: rgba(13, 32, 50, .85);
    border-radius: 30px;
    padding: 10px 15px;
    color: #d7e8fa;
    font-size: 12px;
}

.pill-dot {
    width: 7px;
    height: 7px;
    flex: 0 0 7px;
    background: #67e8a5;
    border-radius: 50%;
}

/* Cybersecurity artwork */
.hero-art {
    width: 100%;
    border-radius: 14px;
    display: block;
    object-fit: contain;
}

/* Section headings */
.section-label {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 20px;
    font-weight: 600;
    color: #eff6ff;
    margin: 30px 0 16px;
}

.section-number {
    color: #39d8ef;
    margin-right: 10px;
}

.helper {
    color: #a9bfd8;
    font-size: 12px;
    line-height: 1.7;
}

/* URL input */
div[data-testid="stTextInput"] label {
    color: #f0f5ff !important;
    font-weight: 600 !important;
}

div[data-testid="stTextInput"] input {
    background: #0a1727 !important;
    color: #eef6ff !important;
    border: 1px solid #526980 !important;
    border-radius: 10px !important;
    min-height: 50px !important;
    font-size: 15px !important;
}

div[data-testid="stTextInput"] input:focus {
    border-color: #39d8ef !important;
    box-shadow: 0 0 0 1px rgba(57, 216, 239, .3) !important;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    border-color: #223a50 !important;
    border-radius: 14px !important;
}

/* Buttons */
.stButton > button {
    background: #39d8ef !important;
    color: #041321 !important;
    border: 1px solid #39d8ef !important;
    border-radius: 10px !important;
    min-height: 49px !important;
    font-weight: 700 !important;
}

.stButton > button p,
.stButton > button span {
    color: #041321 !important;
    font-weight: 700 !important;
}

.stButton > button:hover {
    background: #8beefa !important;
    border-color: #8beefa !important;
}

/* Result panels */
.panel {
    background: linear-gradient(145deg, #0f1e30, #091625);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 22px;
    margin: 12px 0;
}

.panel-label {
    font-size: 10px;
    color: #91abc6;
    letter-spacing: 1.8px;
    text-transform: uppercase;
    font-weight: 700;
}

.result-heading {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 21px;
    font-weight: 600;
    color: #eff6ff;
    margin: 10px 0 5px;
    overflow-wrap: anywhere;
}

.status {
    display: inline-block;
    padding: 7px 12px;
    border-radius: 8px;
    font-size: 12px;
    font-weight: 700;
    border: 1px solid;
    margin: 8px 0 12px;
}

.status-good {
    color: #78edb1;
    border-color: #24694c;
    background: #103427;
}

.status-warn {
    color: #ffd48b;
    border-color: #795c2e;
    background: #392b17;
}

.status-bad {
    color: #ff9eaa;
    border-color: #7a3646;
    background: #3b1d29;
}

.reason {
    border: 1px solid #25394f;
    background: rgba(13, 27, 43, .85);
    border-radius: 10px;
    padding: 12px 14px;
    color: #c8d6e8;
    margin: 8px 0;
    font-size: 13px;
    line-height: 1.6;
    overflow-wrap: anywhere;
}

div[data-testid="stMetric"] {
    background: rgba(10, 25, 42, .65);
    border: 1px solid #22384e;
    border-radius: 12px;
    padding: 14px;
}

div[data-testid="stMetricLabel"] {
    color: #a9bfd8 !important;
}

div[data-testid="stMetricValue"] {
    color: #39d8ef !important;
}

div[data-testid="stProgress"] > div > div {
    background: linear-gradient(90deg, #739bff, #39d8ef);
}

div[data-testid="stProgress"] > div {
    background: #223147;
}

div[data-testid="stExpander"] {
    background: #0b1929;
    border: 1px solid #26394f;
    border-radius: 12px;
}

hr {
    border-color: #243247 !important;
}

.security-note {
    border-left: 3px solid #39d8ef;
    background: rgba(12, 28, 45, .85);
    border-radius: 4px 10px 10px 4px;
    padding: 13px 16px;
    margin-top: 24px;
    color: #aebfd3;
    font-size: 12px;
    line-height: 1.7;
}

.footer {
    border-top: 1px solid #1d2a3c;
    margin-top: 44px;
    padding-top: 18px;
    color: #8296af;
    font-size: 11px;
    display: flex;
    justify-content: space-between;
    gap: 12px;
    flex-wrap: wrap;
}

@media (max-width: 800px) {
    .block-container {
        padding-top: 2rem !important;
    }

    .brand {
        gap: 12px;
        margin-bottom: 30px;
    }

    .brand-icon {
        width: 48px;
        height: 48px;
        flex-basis: 48px;
        padding: 5px;
    }

    .brand-name {
        font-size: clamp(16px, 3vw, 23px);
    }

    .brand-sub {
        font-size: 9px;
        letter-spacing: 1px;
    }

    .hero-title {
        font-size: 33px;
    }
}
</style>
"""), unsafe_allow_html=True)


# =========================================================
# HEADER
# =========================================================
icon_col, title_col = st.columns([0.09, 0.91], gap="small")

with icon_col:
    if LOGO_PATH.is_file():
        logo_base64 = base64.b64encode(
            LOGO_PATH.read_bytes()
        ).decode("ascii")

        st.markdown(
            f'<div class="brand-icon">'
            f'<img src="data:image/png;base64,{logo_base64}" '
            f'alt="Cybersecurity logo"></div>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            '<div class="brand-icon">🛡️</div>',
            unsafe_allow_html=True,
        )

with title_col:
    st.markdown(dedent("""
    <div class="brand-name">
        AGENTIC AI-BASED PHISHING URL<br>
        <span class="brand-accent">
            DETECTION AND ANALYSIS SYSTEM
        </span>
    </div>
    <div class="brand-sub">
        INTELLIGENT CYBERSECURITY · AI-POWERED PROTECTION
    </div>
    """), unsafe_allow_html=True)

st.write("")


# =========================================================
# HERO: TEXT LEFT, CYBER IMAGE RIGHT
# =========================================================
hero_left, hero_right = st.columns(
    [1.1, 0.9],
    gap="large",
    vertical_alignment="center",
)

with hero_left:
    st.markdown(dedent("""
    <div class="hero-title">
        Trust, but <span>verify.</span>
    </div>
    <div class="hero-copy">
        Analyze website addresses using machine learning and security rules.
        Explore detected indicators and understand the assessment before
        deciding whether to trust a URL.
    </div>
    <div class="pill">
        <span class="pill-dot"></span>
        Local rules &nbsp;·&nbsp; Machine-learning analysis
    </div>
    """), unsafe_allow_html=True)

with hero_right:
    if IMAGE_PATH.is_file():
        st.image(
            str(IMAGE_PATH),
            use_container_width=True,
        )
    else:
        st.warning(
            "Cybersecurity image not found. Save your hero artwork as "
            "cyber_bg.png beside app.py."
        )


# =========================================================
# URL SCANNER
# =========================================================
st.markdown(dedent("""
<div class="section-label">
    <span class="section-number">01 /</span>
    Inspect a URL
</div>
"""), unsafe_allow_html=True)

with st.container(border=True):
    url_input = st.text_input(
        "Website address",
        placeholder="https://example.com",
        key="url_input",
    )

    button_col, helper_col = st.columns([1, 1.7], gap="medium")

    with button_col:
        analyze_clicked = st.button(
            "⌕  Analyze address",
            type="primary",
            use_container_width=True,
        )

    with helper_col:
        st.markdown(
            '<div class="helper" style="padding-top:12px;">'
            'Enter a URL to inspect its structure and receive an assessment.'
            '</div>',
            unsafe_allow_html=True,
        )


# =========================================================
# ANALYSIS
# =========================================================
if analyze_clicked:
    clean_url = url_input.strip()

    if not clean_url:
        st.warning("Please enter a website address.")

    else:
        try:
            with st.spinner(
                "Inspecting URL and evaluating security signals..."
            ):
                result = run_agent(clean_url)

            status = result.get("status", "Unknown")
            reasons = result.get("reasons", [])
            workflow_log = result.get("workflow_log", [])

            if status == "Invalid URL":
                st.error(
                    "This address could not be validated. "
                    "Check the URL and try again."
                )

                for reason in reasons:
                    st.write(f"• {reason}")

            else:
                rule_status = result.get("rule_status", "Unavailable")
                ml_status = result.get("ml_status", "Unavailable")

                rule_score = max(
                    0.0,
                    min(100.0, float(result.get("rule_score", 0))),
                )
                ml_score = max(
                    0.0,
                    min(100.0, float(result.get("ml_score", 0))),
                )

                ml_result = result.get("ml_result") or {}
                features = ml_result.get("features", {})

                if status == "Likely Phishing":
                    status_class = "status-bad"
                    summary = "Potential phishing indicators detected"
                elif status == "Likely Legitimate":
                    status_class = "status-good"
                    summary = "Signals lean toward legitimate"
                else:
                    status_class = "status-warn"
                    summary = "Further verification recommended"

                st.markdown("---")

                st.markdown(dedent("""
                <div class="section-label">
                    <span class="section-number">02 /</span>
                    Analysis report
                </div>
                """), unsafe_allow_html=True)

                st.markdown(dedent(f"""
                <div class="panel">
                    <div class="panel-label">Final security assessment</div>
                    <div class="result-heading">
                        {html.escape(summary)}
                    </div>
                    <div class="status {status_class}">
                        {html.escape(str(status))}
                    </div>
                    <div class="helper">
                        Assessment combines rule-based inspection and
                        machine-learning classification.
                    </div>
                </div>
                """), unsafe_allow_html=True)

                st.markdown("**Analyzed address**")
                st.code(clean_url, language=None)

                rule_col, ml_col = st.columns(2, gap="medium")

                with rule_col:
                    st.markdown(dedent("""
                    <div class="panel">
                        <div class="panel-label">Detection engine A</div>
                        <div class="result-heading">Security rules</div>
                        <div class="helper">
                            Pattern-based URL inspection
                        </div>
                    </div>
                    """), unsafe_allow_html=True)

                    st.metric(
                        "Rule-based risk score",
                        f"{rule_score:.1f}/100",
                    )
                    st.progress(rule_score / 100)

                    if rule_status == "Likely Phishing":
                        badge_class = "status-bad"
                    elif rule_status == "Suspicious":
                        badge_class = "status-warn"
                    else:
                        badge_class = "status-good"

                    st.markdown(
                        f'<span class="status {badge_class}">'
                        f'{html.escape(str(rule_status))}</span>',
                        unsafe_allow_html=True,
                    )

                with ml_col:
                    st.markdown(dedent("""
                    <div class="panel">
                        <div class="panel-label">Detection engine B</div>
                        <div class="result-heading">Machine learning</div>
                        <div class="helper">
                            Classification using extracted URL features
                        </div>
                    </div>
                    """), unsafe_allow_html=True)

                    st.metric(
                        "Model phishing score",
                        f"{ml_score:.2f}%",
                    )
                    st.progress(ml_score / 100)

                    if ml_status == "Likely Phishing":
                        ml_badge_class = "status-bad"
                    elif ml_status == "Suspicious":
                        ml_badge_class = "status-warn"
                    else:
                        ml_badge_class = "status-good"

                    st.markdown(
                        f'<span class="status {ml_badge_class}">'
                        f'{html.escape(str(ml_status))}</span>',
                        unsafe_allow_html=True,
                    )

                st.markdown(dedent("""
                <div class="section-label">
                    <span class="section-number">03 /</span>
                    Security signals
                </div>
                """), unsafe_allow_html=True)

                if reasons:
                    for reason in reasons:
                        st.markdown(
                            '<div class="reason">↳ &nbsp;'
                            + html.escape(str(reason))
                            + '</div>',
                            unsafe_allow_html=True,
                        )
                else:
                    st.info("No additional indicators were reported.")

                # =================================================
                # STYLED ML FEATURE CARDS
                # =================================================
                with st.expander(
                    "🔬 View Extracted ML Features",
                    expanded=False,
                ):
                    if features:
                        st.markdown(dedent("""
                        <div style="
                            background: linear-gradient(
                                135deg, #0d2033, #091625
                            );
                            border: 1px solid #203b54;
                            border-radius: 12px;
                            padding: 16px;
                            margin-bottom: 16px;
                        ">
                            <div style="
                                color: #39d8ef;
                                font-size: 18px;
                                font-weight: 700;
                            ">URL Feature Analysis</div>
                            <div style="
                                color: #a9bfd8;
                                font-size: 12px;
                                margin-top: 5px;
                            ">
                                Numerical characteristics extracted from
                                the URL and supplied to the
                                machine-learning model.
                            </div>
                        </div>
                        """), unsafe_allow_html=True)

                        feature_items = list(features.items())
                        feature_cols = st.columns(2, gap="medium")

                        for index, (feature_name, feature_value) in enumerate(
                            feature_items
                        ):
                            with feature_cols[index % 2]:
                                display_name = (
                                    feature_name.replace("_", " ").title()
                                )

                                if isinstance(feature_value, float):
                                    display_value = f"{feature_value:.3f}"
                                else:
                                    display_value = str(feature_value)

                                st.markdown(f"""
                                <div style="
                                    background: #0b1a2b;
                                    border: 1px solid #203b54;
                                    border-left: 3px solid #39d8ef;
                                    border-radius: 9px;
                                    padding: 13px 15px;
                                    margin-bottom: 10px;
                                    min-height: 76px;
                                ">
                                    <div style="
                                        color: #a9bfd8;
                                        font-size: 11px;
                                        letter-spacing: .5px;
                                        margin-bottom: 8px;
                                    ">{html.escape(display_name)}</div>
                                    <div style="
                                        color: #39d8ef;
                                        font-family: monospace;
                                        font-size: 20px;
                                        font-weight: 700;
                                        overflow-wrap: anywhere;
                                    ">{html.escape(display_value)}</div>
                                </div>
                                """, unsafe_allow_html=True)

                        st.caption(
                            f"Total features extracted: {len(feature_items)}"
                        )
                    else:
                        st.info("No ML features were returned.")

                # =================================================
                # AGENT WORKFLOW
                # =================================================
                with st.expander("View Agent Workflow"):
                    if workflow_log:
                        for step in workflow_log:
                            st.write(f"✓ {step}")
                    else:
                        st.info("No workflow steps were returned.")

                # =================================================
                # SECURITY NOTE
                # =================================================
                st.markdown(dedent("""
                <div class="security-note">
                    <strong>Security note:</strong>
                    Results are estimates, not guarantees. Verify a website
                    before sharing passwords, payment details, or other
                    sensitive information.
                </div>
                """), unsafe_allow_html=True)

        except Exception as error:
            st.error(
                "The analysis could not be completed. "
                "Check the VS Code terminal for details."
            )
            st.exception(error)


# =========================================================
# FOOTER
# =========================================================
st.markdown("---")

st.markdown(dedent("""
<div class="footer">
    <span>AGENTIC AI-BASED PHISHING URL DETECTION</span>
    <span>Detection insights · Machine learning</span>
</div>
"""), unsafe_allow_html=True)

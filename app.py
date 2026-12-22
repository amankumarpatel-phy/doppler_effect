import numpy as np
import plotly.graph_objects as go
import streamlit as st
from streamlit_autorefresh import st_autorefresh


st.set_page_config(
    page_title="Doppler Effect | Wavefront Laboratory",
    page_icon="〰️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# -----------------------------------------------------------------------------#
# Visual system
# -----------------------------------------------------------------------------#
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Manrope:wght@400;500;600;700;800&display=swap');

    :root {
        --ink: #eaf2fb;
        --muted: #9aabc0;
        --line: rgba(160, 190, 220, .16);
        --panel: rgba(15, 27, 43, .78);
        --cyan: #54e2d1;
        --amber: #ffbd69;
    }
    html, body, [class*="css"] { font-family: 'Manrope', sans-serif; }
    .stApp {
        background:
            radial-gradient(ellipse at 8% 0%, rgba(34, 123, 140, .20), transparent 36%),
            radial-gradient(ellipse at 92% 12%, rgba(66, 83, 160, .17), transparent 32%),
            linear-gradient(145deg, #07111d 0%, #0a1523 54%, #0a101c 100%);
        color: var(--ink);
    }
    [data-testid="stHeader"] { background: rgba(7, 17, 29, .35); }
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, rgba(13, 28, 45, .98), rgba(8, 18, 31, .98));
        border-right: 1px solid var(--line);
    }
    [data-testid="stSidebar"] > div:first-child { padding-top: 1.1rem; }
    .block-container {
        max-width: 1500px;
        padding-top: 1.5rem !important;
        padding-bottom: 6.2rem !important;
    }
    h1, h2, h3 { letter-spacing: -.035em; color: #f3f8ff; }
    .hero {
        border: 1px solid rgba(109, 220, 212, .23);
        background: linear-gradient(110deg, rgba(17, 44, 58, .88), rgba(18, 31, 54, .74));
        border-radius: 22px;
        padding: 23px 26px 21px;
        margin-bottom: 18px;
        box-shadow: 0 16px 48px rgba(0,0,0,.14);
        position: relative;
        overflow: hidden;
    }
    .hero:after {
        content: "";
        position: absolute;
        width: 260px; height: 260px;
        right: -85px; top: -150px;
        border: 1px solid rgba(84,226,209,.16);
        border-radius: 50%;
        box-shadow: 0 0 0 24px rgba(84,226,209,.025), 0 0 0 52px rgba(84,226,209,.02);
        pointer-events: none;
    }
    .eyebrow {
        color: var(--cyan); font: 500 11px 'DM Mono', monospace;
        letter-spacing: .18em; text-transform: uppercase; margin-bottom: 8px;
    }
    .hero-title { font-size: clamp(27px, 3.1vw, 42px); line-height: 1.08; font-weight: 800; margin: 0; }
    .hero-copy { color: #b7c8d9; font-size: 14px; margin: 9px 0 0; max-width: 760px; }
    .tag-row { display:flex; flex-wrap:wrap; gap:8px; margin-top:16px; }
    .tag {
        border: 1px solid rgba(146,177,206,.21); border-radius: 99px;
        color:#c7d7e8; font: 11px 'DM Mono', monospace;
        padding: 6px 10px; background: rgba(255,255,255,.035);
    }
    .section-kicker {
        font: 500 11px 'DM Mono', monospace; text-transform: uppercase;
        letter-spacing: .14em; color: var(--cyan); margin: 5px 0 7px;
    }
    .panel {
        background: var(--panel); border: 1px solid var(--line);
        border-radius: 17px; padding: 16px 17px; margin-bottom: 13px;
    }
    .metric-label {
        color: #9db0c4; font: 500 10px 'DM Mono', monospace;
        letter-spacing: .11em; text-transform: uppercase;
    }
    .metric-value { color:#f5f9ff; font-size: clamp(22px, 2vw, 29px); font-weight:800; margin-top:5px; }
    .metric-note { color:#90a5ba; font-size:11px; margin-top:3px; }
    .metric-accent { color: var(--cyan); }
    .equation {
        padding: 15px 16px; border-radius: 14px;
        background: rgba(4, 13, 23, .58); border: 1px solid rgba(84,226,209,.18);
        color: #eaf8f6; font: 500 17px 'DM Mono', monospace;
        text-align:center; overflow-wrap:anywhere;
    }
    .equation small { display:block; color:#8fa6b9; font: 11px 'Manrope', sans-serif; margin-top:8px; }
    .callout {
        border-left: 3px solid var(--amber); padding: 10px 12px;
        background: rgba(255,189,105,.07); border-radius: 0 10px 10px 0;
        color:#d8e0e9; font-size:12px; line-height:1.55;
    }
    .legend-line { display:flex; align-items:center; gap:8px; color:#aabbd0; font-size:11px; margin:5px 0; }
    .swatch { width:17px; height:3px; border-radius:4px; display:inline-block; }
    .footer-fixed {
        position: fixed; bottom: 0; left: 0; right: 0; z-index: 999999;
        min-height: 46px; display:flex; align-items:center; justify-content:center;
        background: rgba(5, 13, 23, .96); backdrop-filter: blur(14px);
        border-top: 1px solid rgba(84,226,209,.25);
        color:#8fa4b9; font-size:11px; letter-spacing:.045em;
        box-shadow: 0 -8px 30px rgba(0,0,0,.20);
    }
    .footer-fixed strong { color:#dce9f5; font-weight:700; }
    div[data-testid="stMetric"] {
        background: rgba(17, 31, 48, .72); border: 1px solid var(--line);
        padding: 13px 15px; border-radius: 14px;
    }
    div[data-testid="stMetricLabel"] { color:#a9bbce; }
    div[data-testid="stMetricValue"] { color:#f3f8ff; }
    .stSlider [data-baseweb="slider"] { margin-top: .2rem; }
    .stSelectbox label, .stSlider label, .stRadio label, .stCheckbox label {
        color:#d7e3ef !important; font-weight:600; font-size:12px !important;
    }
    .stCaption, small { color:#93a8bd !important; }
    .stButton button { border-radius:10px; }
    [data-testid="stExpander"] {
        background:rgba(14,28,44,.5); border:1px solid var(--line); border-radius:13px;
    }
    @media(max-width: 700px) {
        .block-container { padding-top: .8rem !important; padding-bottom: 5.8rem !important; }
        .hero { padding:18px; border-radius:16px; }
        .hero-copy { font-size:12px; }
        .footer-fixed { min-height:42px; font-size:10px; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# -----------------------------------------------------------------------------#
# Controls
# -----------------------------------------------------------------------------#
st.sidebar.markdown(
    "<div class='eyebrow'>DOPPLER LAB / CONTROL DECK</div>"
    "<h2 style='font-size:23px;margin:0 0 4px;'>Experiment setup</h2>"
    "<p style='color:#93a8bd;font-size:12px;margin:0 0 18px;'>Change the motion of the source and observer.</p>",
    unsafe_allow_html=True,
)

medium_options = {
    "Air · 20 °C": 343.0,
    "Water · approx.": 1480.0,
    "Steel · approx.": 5960.0,
}
medium = st.sidebar.selectbox("Propagation medium", list(medium_options) + ["Custom"])
if medium == "Custom":
    wave_speed = st.sidebar.slider("Wave speed, c (m/s)", 100, 8000, 343, 10)
else:
    wave_speed = medium_options[medium]
    st.sidebar.caption(f"Reference wave speed: {wave_speed:,.0f} m/s")

st.sidebar.markdown("---")
frequency = st.sidebar.slider("Emitted frequency, f₀ (Hz)", 100, 1500, 500, 25)
st.sidebar.markdown("<div class='section-kicker'>MOVING SOURCE</div>", unsafe_allow_html=True)
source_beta = st.sidebar.slider("Source speed, |vₛ| / c", 0.0, 0.85, 0.35, 0.01)
source_direction = st.sidebar.radio(
    "Source direction",
    ["Towards observer", "Away from observer"],
    horizontal=False,
    index=0,
)
st.sidebar.markdown("<div class='section-kicker'>MOVING OBSERVER</div>", unsafe_allow_html=True)
observer_beta = st.sidebar.slider("Observer speed, |vₒ| / c", 0.0, 0.85, 0.15, 0.01)
observer_direction = st.sidebar.radio(
    "Observer direction",
    ["Towards source", "Away from source"],
    horizontal=False,
    index=0,
)
show_wavefronts = st.sidebar.checkbox("Show emitted wavefronts", value=True)
show_tracks = st.sidebar.checkbox("Show motion tracks", value=True)

source_sign = 1.0 if source_direction == "Towards observer" else -1.0
observer_sign = 1.0 if observer_direction == "Towards source" else -1.0
beta_source_signed = source_sign * source_beta
beta_observer_signed = observer_sign * observer_beta
source_speed = source_beta * wave_speed
observer_speed = observer_beta * wave_speed
lambda_0 = wave_speed / frequency
frequency_ratio = (1.0 + beta_observer_signed) / (1.0 - beta_source_signed)
observed_frequency = frequency * frequency_ratio
wavefront_spacing_toward_observer = lambda_0 * (1.0 - beta_source_signed)
shift_percent = (frequency_ratio - 1.0) * 100.0

# -----------------------------------------------------------------------------#
# Header and simulation time
# -----------------------------------------------------------------------------#
st.markdown(
    """
    <div class="hero">
      <div class="eyebrow">CLASSICAL WAVES · INTERACTIVE PHYSICS SIMULATION</div>
      <h1 class="hero-title">The Doppler Effect</h1>
      <p class="hero-copy">
        Watch wavefronts bunch up in front of a moving source and spread out behind it.
        Move the source, move the observer, and see the received frequency respond in real time.
      </p>
      <div class="tag-row">
        <span class="tag">2D WAVEFRONT MODEL</span>
        <span class="tag">MOVING SOURCE + OBSERVER</span>
        <span class="tag">CLASSICAL SOUND WAVES</span>
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# Session-backed playback state. The auto-refresh reruns this script at a
# controlled rate while playback is active, creating a true live simulation.
if "sim_playing" not in st.session_state:
    st.session_state.sim_playing = False
if "sim_time_slider" not in st.session_state:
    st.session_state.sim_time_slider = 6.0

play_col, reset_col, status_col = st.columns([1, 1, 3])
with play_col:
    if st.button("Ⅱ  Pause" if st.session_state.sim_playing else "▶  Play",
                 use_container_width=True, type="primary"):
        st.session_state.sim_playing = not st.session_state.sim_playing
with reset_col:
    if st.button("↺  Reset", use_container_width=True):
        st.session_state.sim_time_slider = 0.0
        st.session_state.sim_playing = False
with status_col:
    playback_label = "LIVE · wavefronts advancing" if st.session_state.sim_playing else "PAUSED · drag the time slider"
    st.markdown(
        f"<div style='padding:10px 4px;color:#9eb2c7;font:11px DM Mono,monospace;letter-spacing:.08em;'>"
        f"{playback_label}</div>",
        unsafe_allow_html=True,
    )

if st.session_state.sim_playing:
    st_autorefresh(interval=100, key="doppler_simulation_refresh")
    st.session_state.sim_time_slider += 0.08
    if st.session_state.sim_time_slider >= 9.0:
        st.session_state.sim_time_slider = 9.0
        st.session_state.sim_playing = False

time_cycles = st.slider(
    "Simulation time · emission cycles",
    min_value=0.0,
    max_value=9.0,
    step=0.1,
    key="sim_time_slider",
    help="Press Play for continuous motion, or drag this control to inspect any instant.",
)
time_seconds = time_cycles / frequency

# -----------------------------------------------------------------------------#
# Build spatial wavefront simulation. One unit on the plot equals one
# wavelength emitted by a stationary source (lambda_0).
# -----------------------------------------------------------------------------#
def make_wavefront_figure(t_cycles: float) -> go.Figure:
    fig = go.Figure()

    source_x = -10.0 + beta_source_signed * t_cycles
    observer_x = 10.0 - beta_observer_signed * t_cycles

    if show_tracks:
        fig.add_trace(
            go.Scatter(
                x=[-10.0, source_x],
                y=[0, 0],
                mode="lines",
                line=dict(color="rgba(255,189,105,.8)", width=2, dash="dash"),
                name="Source path",
                hoverinfo="skip",
            )
        )
        fig.add_trace(
            go.Scatter(
                x=[10.0, observer_x],
                y=[0, 0],
                mode="lines",
                line=dict(color="rgba(175,190,213,.65)", width=2, dash="dot"),
                name="Observer path",
                hoverinfo="skip",
            )
        )

    if show_wavefronts:
        emitted_cycles = np.arange(0.0, t_cycles + 1e-8, 1.0)
        circle_theta = np.linspace(0, 2 * np.pi, 241)
        for index, emission_time in enumerate(emitted_cycles):
            radius = max(0.0, t_cycles - emission_time)
            centre_x = -10.0 + beta_source_signed * emission_time
            x = centre_x + radius * np.cos(circle_theta)
            y = radius * np.sin(circle_theta)
            # Alternate subtle tones to make individual emission events legible.
            line_color = "#54e2d1" if index % 2 == 0 else "#7aa7ff"
            fig.add_trace(
                go.Scatter(
                    x=x,
                    y=y,
                    mode="lines",
                    line=dict(color=line_color, width=2.2 if index == len(emitted_cycles)-1 else 1.55),
                    opacity=0.95 if index == len(emitted_cycles)-1 else 0.58,
                    name="Wavefronts" if index == 0 else None,
                    showlegend=(index == 0),
                    customdata=np.full(len(x), emission_time),
                    hovertemplate="Emission cycle: %{customdata:.1f}<extra>Wavefront</extra>",
                )
            )

    # Source and observer markers.
    fig.add_trace(
        go.Scatter(
            x=[source_x], y=[0], mode="markers+text",
            marker=dict(size=17, color="#ffbd69", symbol="diamond",
                        line=dict(color="#fff0d8", width=1.5)),
            text=["SOURCE"], textposition="top center",
            textfont=dict(color="#ffcf91", size=11, family="Manrope"),
            name="Source", hovertemplate="Source<br>x = %{x:.2f} λ₀<extra></extra>",
        )
    )
    fig.add_trace(
        go.Scatter(
            x=[observer_x], y=[0], mode="markers+text",
            marker=dict(size=16, color="#eaf2fb", symbol="circle",
                        line=dict(color="#7aa7ff", width=3)),
            text=["OBSERVER"], textposition="top center",
            textfont=dict(color="#dce8f8", size=11, family="Manrope"),
            name="Observer", hovertemplate="Observer<br>x = %{x:.2f} λ₀<extra></extra>",
        )
    )

    fig.add_hline(y=0, line_width=1, line_dash="dash", line_color="rgba(175,195,218,.18)")
    fig.update_layout(
        height=560,
        margin=dict(l=18, r=18, t=28, b=18),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(5,13,23,.48)",
        font=dict(family="Manrope", color="#dce8f5", size=11),
        legend=dict(
            orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0,
            bgcolor="rgba(0,0,0,0)", font=dict(size=10, color="#bacadd"),
        ),
        xaxis=dict(
            title="Position  (stationary-source wavelengths, λ₀)",
            range=[-20, 20], zeroline=False, gridcolor="rgba(151,178,205,.10)",
            linecolor="rgba(151,178,205,.18)", ticksuffix=" λ₀",
        ),
        yaxis=dict(
            title="Transverse position  (λ₀)",
            range=[-10, 10], zeroline=False, gridcolor="rgba(151,178,205,.10)",
            linecolor="rgba(151,178,205,.18)", scaleanchor="x", scaleratio=1,
        ),
        hoverlabel=dict(bgcolor="#102238", bordercolor="#54e2d1", font_color="#f1f7ff"),
    )
    return fig


# -----------------------------------------------------------------------------#
# Main dashboard
# -----------------------------------------------------------------------------#
left, right = st.columns([1.72, 1], gap="large")

with left:
    st.markdown("<div class='section-kicker'>LIVE SPATIAL MODEL</div>", unsafe_allow_html=True)
    st.markdown("### Wavefront propagation")
    st.caption(
        f"t = {time_cycles:.1f} emission cycles  ·  {time_seconds:.4f} s  ·  "
        f"λ₀ = {lambda_0:.3f} m"
    )
    st.plotly_chart(
        make_wavefront_figure(time_cycles),
        use_container_width=True,
        config={"displaylogo": False, "scrollZoom": True, "responsive": True},
    )
    st.caption(
        "The plot is a finite-time wavefront snapshot. The frequency readout uses the "
        "steady-state classical Doppler relation; it does not wait for a wavefront "
        "emitted at t = 0 to reach the observer."
    )
    st.markdown(
        "<div class='legend-line'><span class='swatch' style='background:#54e2d1'></span>"
        "Successive circular wavefronts &nbsp; "
        "<span class='swatch' style='background:#ffbd69'></span> Source &nbsp; "
        "<span class='swatch' style='background:#eaf2fb'></span> Observer</div>",
        unsafe_allow_html=True,
    )

with right:
    st.markdown("<div class='section-kicker'>RECEIVED SIGNAL</div>", unsafe_allow_html=True)
    st.markdown("### What the observer hears")
    m1, m2 = st.columns(2)
    with m1:
        st.metric("Observed frequency", f"{observed_frequency:,.1f} Hz", f"{shift_percent:+.1f}%")
    with m2:
        st.metric("Wavefront spacing", f"{wavefront_spacing_toward_observer:.3f} m")
    st.caption("Along the source–observer line; set by source motion, not observer speed.")

    m3, m4 = st.columns(2)
    with m3:
        st.metric("Source speed", f"{source_speed:,.1f} m/s", f"{source_beta:.2f} c")
    with m4:
        st.metric("Observer speed", f"{observer_speed:,.1f} m/s", f"{observer_beta:.2f} c")

    st.markdown("<div class='panel'>", unsafe_allow_html=True)
    st.markdown("<div class='metric-label'>CLASSICAL DOPPLER RELATION</div>", unsafe_allow_html=True)
    st.markdown(
        "<div class='equation'>"
        "f<sub>obs</sub> = f<sub>0</sub> "
        "<span style='white-space:nowrap'>(c + v<sub>o</sub>)</span> / "
        "<span style='white-space:nowrap'>(c − v<sub>s</sub>)</span>"
        "<small>Signed velocities are positive when each body moves towards the other. Observer motion changes encounter rate, not medium-frame wavefront spacing.</small>"
        "</div>",
        unsafe_allow_html=True,
    )
    st.markdown(
        f"<p style='color:#b7c8d9;font-size:12px;margin:12px 0 4px;'>"
        f"f<sub>obs</sub> = {frequency:,.0f} × "
        f"({1 + observer_beta_signed:.2f}) / ({1 - beta_source_signed:.2f}) "
        f"= <b style='color:#54e2d1'>{observed_frequency:,.1f} Hz</b></p>",
        unsafe_allow_html=True,
    )
    st.markdown("</div>", unsafe_allow_html=True)

    if abs(shift_percent) < 0.05:
        interpretation = "No appreciable frequency shift: the relative radial motion is zero."
    elif shift_percent > 0:
        interpretation = "The received frequency is higher: wavefronts pass the observer more frequently, producing an upward pitch shift."
    else:
        interpretation = "The received frequency is lower: wavefronts pass the observer less frequently, producing a downward pitch shift."
    st.markdown(
        f"<div class='callout'><b>PHYSICAL INTERPRETATION</b><br>{interpretation}</div>",
        unsafe_allow_html=True,
    )

    st.markdown("<div class='section-kicker' style='margin-top:18px;'>DIRECTION CHECK</div>", unsafe_allow_html=True)
    source_word = "approaching" if source_sign > 0 else "receding"
    observer_word = "approaching" if observer_sign > 0 else "receding"
    st.markdown(
        f"<div class='panel' style='font-size:12px;color:#c0d0e0;line-height:1.75;'>"
        f"<b style='color:#ffbd69;'>Source:</b> {source_word} the observer<br>"
        f"<b style='color:#c8d7eb;'>Observer:</b> {observer_word} the source<br>"
        f"<b style='color:#54e2d1;'>Frequency ratio:</b> {frequency_ratio:.3f} × emitted frequency"
        f"</div>",
        unsafe_allow_html=True,
    )

# -----------------------------------------------------------------------------#
# Parameter response curve
# -----------------------------------------------------------------------------#
st.markdown("---")
st.markdown("<div class='section-kicker'>EXPLORE THE RELATION</div>", unsafe_allow_html=True)
st.markdown("### How source speed changes the received frequency")
st.caption(
    "The curve varies source speed while keeping the selected observer speed and both directions fixed."
)

beta_sweep = np.linspace(0.0, 0.85, 180)
ratio_sweep = (1.0 + observer_beta_signed) / (1.0 - source_sign * beta_sweep)
frequency_sweep = frequency * ratio_sweep

response_fig = go.Figure()
response_fig.add_trace(
    go.Scatter(
        x=beta_sweep, y=frequency_sweep, mode="lines",
        line=dict(color="#54e2d1", width=3),
        fill="tozeroy", fillcolor="rgba(84,226,209,.08)",
        name="Observed frequency",
        hovertemplate="Source speed: %{x:.2f} c<br>Observed frequency: %{y:.1f} Hz<extra></extra>",
    )
)
response_fig.add_trace(
    go.Scatter(
        x=[source_beta], y=[observed_frequency], mode="markers",
        marker=dict(size=12, color="#ffbd69", line=dict(color="#fff0d8", width=2)),
        name="Current setting",
        hovertemplate="Current setting<br>%{x:.2f} c<br>%{y:.1f} Hz<extra></extra>",
    )
)
response_fig.update_layout(
    height=300, margin=dict(l=18, r=18, t=18, b=18),
    paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(5,13,23,.48)",
    font=dict(family="Manrope", color="#dce8f5", size=11),
    xaxis=dict(title="Source speed magnitude  (|vₛ| / c)", range=[0, .85],
               gridcolor="rgba(151,178,205,.10)", zeroline=False),
    yaxis=dict(title="Observed frequency  (Hz)", gridcolor="rgba(151,178,205,.10)",
               zeroline=False),
    legend=dict(orientation="h", y=1.12, x=0, bgcolor="rgba(0,0,0,0)"),
    hoverlabel=dict(bgcolor="#102238", bordercolor="#54e2d1", font_color="#f1f7ff"),
)
st.plotly_chart(
    response_fig, use_container_width=True,
    config={"displaylogo": False, "responsive": True},
)

# -----------------------------------------------------------------------------#
# Concept notes
# -----------------------------------------------------------------------------#
with st.expander("Understand the simulation · assumptions and key ideas"):
    c1, c2 = st.columns(2)
    with c1:
        st.markdown(
            """
            **1 · What each circle represents**

            A source emits successive wavefronts at equal time intervals. In one
            emitted period, a wavefront travels one stationary-source wavelength.
            The source may move between emissions, so the centres of successive
            circles are displaced.

            **2 · Why the wavefronts bunch up**

            When the source moves towards the observer, each new wavefront starts
            farther along the direction of travel. The spacing in front decreases;
            the spacing behind increases.
            """
        )
    with c2:
        st.markdown(
            """
            **3 · Why the observed frequency changes**

            The observer measures how often wavefronts pass their location.
            Observer motion changes the rate of encounter; source motion changes
            the spacing between successive wavefronts.

            **4 · Model limits**

            This is the classical Doppler effect for sound in a stationary medium.
            Velocities are kept below 0.85c, so this model does not show shock waves
            or supersonic propagation. It is not the relativistic light Doppler effect.
            """
        )

st.markdown(
    "<div class='callout'>"
    "<b>Teaching note:</b> The spatial plot is normalized: one horizontal/vertical "
    "unit equals λ₀, the wavelength of the source when stationary. The selected "
    "medium sets the physical wave speed and converts the normalized motion into m/s."
    "</div>",
    unsafe_allow_html=True,
)

# Fixed to the viewport: it remains visible while the simulation page is scrolled.
st.markdown(
    "<div class='footer-fixed'>Made by&nbsp; <strong>Aman Kumar Patel</strong></div>",
    unsafe_allow_html=True,
)

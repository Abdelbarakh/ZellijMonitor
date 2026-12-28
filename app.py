"""ZellijMonitor · a synthetic agent-telemetry console."""

from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st

from src.models import AGENTS, OUTCOMES, TOOLS, Pricing
from src.repository import EventRepository
from src.service import Monitor, filter_events, summarize

ROOT = Path(__file__).parent
LOGO = ROOT / "assets" / "monitor.png"
st.set_page_config(
    page_title="ZellijMonitor | Agent telemetry",
    page_icon=str(LOGO),
    layout="wide",
)
st.markdown("""
<style>
.block-container {max-width:1320px;padding-top:1.75rem;padding-bottom:3rem}
h1,h2,h3 {letter-spacing:-.04em}
.st-key-hud [data-testid="stMetric"] {
  border-width:2px;box-shadow:3px 3px 0 rgba(53,115,91,.25);padding:.8rem
}
.st-key-hud [data-testid="stMetricValue"] {font-family:monospace;letter-spacing:-.05em}
.st-key-console [data-testid="stVerticalBlockBorderWrapper"] {border-width:2px}
.st-key-hud [data-testid="stMetricLabel"] {font-family:monospace;font-size:.8rem}
[data-testid="stImage"] img {image-rendering:pixelated}
@media (max-width:640px) {
  .block-container {padding-top:1.5rem}
  h1 {font-size:clamp(1.38rem,6vw,1.8rem)!important}
  .st-key-hud [data-testid="stHorizontalBlock"] {flex-wrap:wrap;gap:.45rem}
  .st-key-hud [data-testid="stColumn"] {flex:1 1 43%;min-width:0!important}
  .st-key-hud [data-testid="stMetric"] {padding:.6rem}
  .st-key-hud [data-testid="stMetricValue"] {font-size:clamp(1.25rem,5.5vw,1.55rem)!important}
}
</style>
""", unsafe_allow_html=True)

if "monitor" not in st.session_state:
    st.session_state.monitor = Monitor(EventRepository())
    st.session_state.monitor.load_demo()
monitor = st.session_state.monitor

with st.container(horizontal=True, vertical_alignment="center"):
    st.image(str(LOGO), width=72)
    with st.container():
        st.title("ZellijMonitor", anchor=False)
        st.caption("Agent telemetry · session-local sandbox")
st.warning("All calls, durations and tokens are simulated. No live agent is connected.", icon=":material/info:")

with st.expander("Filters & estimated pricing", expanded=False):
    f1, f2, f3 = st.columns(3)
    agent = f1.selectbox("Agent", ("All", *AGENTS))
    tool = f2.selectbox("Tool", ("All", *TOOLS))
    outcome = f3.selectbox("Outcome", ("All", *OUTCOMES))
    p1, p2 = st.columns(2)
    input_rate = p1.number_input("Input USD / 1M tokens", 0.0, 1000.0, 0.15, 0.01)
    output_rate = p2.number_input("Output USD / 1M tokens", 0.0, 1000.0, 0.60, 0.01)

pricing = Pricing(input_rate, output_rate)
events = filter_events(
    monitor.repository.list(),
    None if agent == "All" else agent,
    None if tool == "All" else tool,
    None if outcome == "All" else outcome,
)
summary = summarize(events, pricing)
with st.container(key="hud"):
    cols = st.columns(5)
    cols[0].metric("CALLS", summary.count, border=True)
    cols[1].metric("SUCCESS", f"{summary.success_rate:.0%}", border=True)
    cols[2].metric("P95 LATENCY (ms)", f"{summary.latency_p95_ms:,}", border=True)
    cols[3].metric("TOKENS", f"{summary.input_tokens + summary.output_tokens:,}", border=True)
    cols[4].metric("EST. COST", f"${summary.estimated_cost_usd:.5f}", border=True)
st.caption(f"{summary.failed} failed · {summary.blocked} blocked · {summary.successful} successful · estimates, not provider billing")

with st.container(key="console"):
    charts, distribution = st.columns([3, 2], gap="medium")
    frame = pd.DataFrame(
        [{
            "Time": e.timestamp,
            "Agent": e.agent,
            "Tool": e.tool,
            "Outcome": e.outcome,
            "Latency (ms)": e.latency_ms,
            "Input": e.input_tokens,
            "Output": e.output_tokens,
            "Est. USD": round(pricing.estimate(e), 6),
        } for e in events]
    )
    if not frame.empty:
        with charts.container(border=True):
            st.subheader("Latency trace", anchor=False)
            trace = alt.Chart(frame).mark_line(point=True, color="#00A88C").encode(
                x=alt.X("Time:T", title="Event time (UTC)", scale=alt.Scale(type="utc")),
                y=alt.Y("Latency (ms):Q", title="Latency (ms)"),
                tooltip=["Time:T", "Agent:N", "Tool:N", "Outcome:N", "Latency (ms):Q"],
            ).properties(height=220)
            st.altair_chart(trace, use_container_width=True)
        with distribution.container(border=True):
            st.subheader("Calls by agent", anchor=False)
            counts = frame.groupby(["Agent", "Outcome"]).size().rename("Calls").reset_index()
            bars = alt.Chart(counts).mark_bar().encode(
                x=alt.X("Calls:Q", title="Calls"),
                y=alt.Y("Agent:N", title=None),
                color=alt.Color("Outcome:N", scale=alt.Scale(
                    domain=list(OUTCOMES),
                    range=["#009E75", "#E27666", "#DEAA42"],
                )),
                tooltip=["Agent:N", "Outcome:N", "Calls:Q"],
            ).properties(height=220)
            st.altair_chart(bars, use_container_width=True)
    else:
        st.info("No events match these filters. Reset the filters or record a mock event.")

    log, sim = st.columns([3, 2], gap="medium")
    with log.container(border=True):
        st.subheader("Event history", anchor=False)
        if not frame.empty:
            st.dataframe(
                frame,
                hide_index=True,
                use_container_width=True,
                height=320,
                column_config={"Time": st.column_config.DatetimeColumn(format="YYYY-MM-DD HH:mm:ss")},
            )
            st.caption("Only allowlisted metadata is retained. No prompts, responses or arguments.")
        else:
            st.caption("No events to display.")
    with sim.container(border=True):
        st.subheader("Simulate a call", anchor=False)
        with st.form("simulate", clear_on_submit=False):
            sim_agent = st.selectbox("Mock agent", AGENTS)
            sim_tool = st.selectbox("Mock tool", TOOLS)
            sim_outcome = st.selectbox("Mock outcome", OUTCOMES)
            latency = st.number_input("Latency (ms)", 0, 60_000, 240)
            c1, c2 = st.columns(2)
            tokens_in = c1.number_input("Input tokens", 0, 1_000_000, 200)
            tokens_out = c2.number_input("Output tokens", 0, 1_000_000, 80)
            submit = st.form_submit_button("Record mock event", type="primary", use_container_width=True)
        if submit:
            monitor.record({
                "agent": sim_agent, "tool": sim_tool, "outcome": sim_outcome,
                "latency_ms": latency, "input_tokens": tokens_in, "output_tokens": tokens_out,
            })
            st.rerun()
        a, b = st.columns(2)
        if a.button("Reset sample", use_container_width=True):
            monitor.load_demo()
            st.rerun()
        if b.button("Clear events", use_container_width=True):
            monitor.repository.clear()
            st.rerun()
st.caption("Local simulation · 1,000-event session buffer · no credentials, no live tool execution.")

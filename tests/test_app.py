from pathlib import Path

from streamlit.testing.v1 import AppTest


def test_monitor_ui():
    app = AppTest.from_file(Path(__file__).parents[1] / "app.py", default_timeout=20).run()
    assert not app.exception
    assert app.metric[0].value == "48"
    next(b for b in app.button if b.label == "Record mock event").click().run()
    assert not app.exception
    assert app.metric[0].value == "49"
    next(b for b in app.button if b.label == "Clear events").click().run()
    assert not app.exception
    assert app.metric[0].value == "0"
    next(b for b in app.button if b.label == "Reset sample").click().run()
    assert app.metric[0].value == "48"


def test_dashboard_filters_match_demo_counts():
    app = AppTest.from_file(Path(__file__).parents[1] / "app.py", default_timeout=20).run()
    next(s for s in app.selectbox if s.label == "Outcome").select("failure").run()
    assert not app.exception
    assert app.metric[0].value == "9"
    assert app.metric[1].value == "0%"

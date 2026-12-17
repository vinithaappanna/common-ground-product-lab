"""Smoke tests for the Streamlit app and response controls."""

from pathlib import Path

from streamlit.testing.v1 import AppTest

APP = Path(__file__).with_name("streamlit_app.py")


def test_dashboard_responds_to_controls() -> None:
    app = AppTest.from_file(str(APP), default_timeout=25).run()
    assert not app.exception
    assert app.title[0].value == "Where do views overlap?"
    assert "Independent" in app.multiselect[0].value
    app.multiselect[0].set_value(["Independent"]).run()
    app.radio[0].set_value("Oppose").run()
    assert not app.exception
    assert any("| Independent |" in item.value for item in app.markdown)
    assert not any("| Democrat |" in item.value for item in app.markdown)
    app.multiselect[0].set_value([]).run()
    assert app.info[0].value == "Choose at least one group to compare."

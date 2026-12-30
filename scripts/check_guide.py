"""Run with the Streamlit application dependencies installed."""
from pathlib import Path

from streamlit.testing.v1 import AppTest

app = Path(__file__).resolve().parents[1] / "cs_greffe_os/app.py"
test = AppTest.from_file(str(app), default_timeout=60).run()
assert not test.exception
assert any(item.label == "Aide · Maitre TRé" for item in test.expander)
for question in test.selectbox[0].options[1:]:
    test.selectbox[0].select(question).run()
    assert not test.exception
    answer = test.info[0].value
    test.text_input[0].input(question).run()
    assert test.info[0].value == answer
    test.text_input[0].input("").run()
test.text_input[0].input("xyzzy").run()
assert "Précisez" in test.info[0].value

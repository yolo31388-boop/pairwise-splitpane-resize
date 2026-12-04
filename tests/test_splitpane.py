import pytest
import web.splitpane as mod

CASES = [
    ("spl_persist_width", (1,)),
    ("spl_min_width", (1,)),
    ("spl_event_intercept", (1,)),
    ("spl_container_ratio", (1,)),
    ("spl_doubletap_reset", (1,)),
    ("spl_pointer_capture", (1,)),
    ("load_splitpane", (1,)),
    ("build_splitpane", (1,)),
    ("render_splitpane", (1,)),
    ("validate_splitpane", (1,)),
    ("metrics_splitpane", (1,)),
    ("audit_splitpane", (1,)),
    ("fallback_splitpane", (1,)),
    ("determinism_splitpane", (1,)),
    ("replay_splitpane", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None

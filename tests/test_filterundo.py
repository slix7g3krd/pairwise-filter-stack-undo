import pytest
import mobile.filterundo as mod

CASES = [
    ("fsu_stack_sync", (1,)),
    ("fsu_render_generation", (1,)),
    ("fsu_export_pipeline", (1,)),
    ("fsu_incremental_history", (1,)),
    ("fsu_compare_lifecycle", (1,)),
    ("fsu_memory_cap", (1,)),
    ("load_filterundo", (1,)),
    ("build_filterundo", (1,)),
    ("render_filterundo", (1,)),
    ("validate_filterundo", (1,)),
    ("metrics_filterundo", (1,)),
    ("audit_filterundo", (1,)),
    ("fallback_filterundo", (1,)),
    ("determinism_filterundo", (1,)),
    ("replay_filterundo", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None

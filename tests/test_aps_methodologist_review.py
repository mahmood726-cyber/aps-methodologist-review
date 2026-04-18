import importlib.util
import json
from pathlib import Path


def load_module():
    script_path = Path(__file__).resolve().parents[1] / "simulation.py"
    spec = importlib.util.spec_from_file_location("aps_methodologist_review_simulation", script_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_main_writes_relative_report(tmp_path):
    module = load_module()

    projects_root = tmp_path / "projects"
    upstream_dir = projects_root / "aleph-point-synthesis"
    upstream_dir.mkdir(parents=True)
    (upstream_dir / "certification.json").write_text(json.dumps({"status": "UNIVERSAL_TRUTH_CERTIFIED"}), encoding="utf-8")

    report_root = tmp_path / "report"
    report_root.mkdir()

    result = module.main(project_root=report_root, projects_root=projects_root)

    report_path = report_root / "audit_report.json"
    assert report_path.exists()
    assert result["status"] == "OMEGA_TIER_CERTIFIED"
    assert len(result["audit_dialogue"]) == 4

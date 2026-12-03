"""Verify System Tune editors stay aligned with bundled companion configs."""

import importlib.util
import os
from pathlib import Path
import tempfile

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("griffinhub_system_tune_tests", ROOT / "griffinhub.py")
g = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)
app = g.QApplication.instance() or g.QApplication([])


def check(condition, message):
    print(("PASS " if condition else "FAIL ") + message)
    return bool(condition)


results = []
with tempfile.TemporaryDirectory(prefix="gh-system-tune-test-") as td:
    temp = Path(td)
    g.GT_SENTRY_CONFIG = temp / "sentry-config.yaml"
    g.GT_SENTRY_CONFIG.write_text("thresholds:\n  cpu_count_mode: physical\n")
    sentry = g._GtSentryTab()
    results.append(check(
        sentry._cpu_count_mode.currentText() == "physical"
        and sentry._never_touch.toPlainText()
        and sentry._gaming_markers.toPlainText(),
        "Sentry editor merges partial config over the 3.3.0 defaults",
    ))
    results.append(check(
        sentry._sentry_install_btn.text() == "Install Process Sentry 3.3.0",
        "Sentry install control identifies the bundled release",
    ))
    results.append(check(
        g.GT_SENTRY_VERSION == "3.3.0"
        and "Delegate=cpu io" in (ROOT / "griffinhub" / "bundled" /
                                  "process-sentry" / "resource-sentry.service").read_text(),
        "Sentry 3.3.0 service delegates cgroup controllers",
    ))
    install_calls = []
    g.gt_pkexec_run = lambda argv: install_calls.append(argv) or (True, "")
    install_ok, _ = g.gt_install_process_sentry()
    install_script = install_calls[-1][2] if install_calls else ""
    results.append(check(
        install_ok
        and 'if [ ! -f /etc/process-sentry/config.yaml ]; then' in install_script
        and 'install -m 644 "$CONFIG" /etc/process-sentry/config.yaml' in install_script,
        "Sentry installer seeds the bundled 3.3.0 config without overwriting user config",
    ))

    captured = []

    def capture_write(fn, *args, **kwargs):
        captured.append(args)

    g.gt_run_bg = capture_write
    sentry._raw_edit.clear()
    sentry._cgroup_enabled.setChecked(False)
    sentry._cpu_quota_throttled.setValue(55)
    sentry._cpu_weight_throttled.setValue(250)
    sentry._io_weight_throttled.setValue(40)
    sentry._save_config()
    sentry_saved = g._yaml_safe_load(captured[-1][1])
    results.append(check(
        sentry_saved["thresholds"]["cpu_count_mode"] == "physical"
        and sentry_saved["cgroup"] == {
            "enabled": False,
            "cpu_quota_throttled": 55,
            "cpu_weight_throttled": 250,
            "io_weight_throttled": 40,
        },
        "Sentry save writes only current 3.3.0 cgroup settings",
    ))
    results.append(check(
        sentry_saved["exclusions"]["never_touch_prefixes"],
        "Sentry save preserves default safety exclusions",
    ))

    g.GT_KERNEL_CONFIG = temp / "kernel-config.sh"
    g.GT_KERNEL_CONFIG.write_text(
        'ZRAM_EXTERNAL_POLICY="defer"\nCPU_TUNING_POLICY="force"\nAUTO_REGEN=0\n'
    )
    g.GT_KERNEL_STATE = temp / "kernel-state.json"
    kernel = g._GtKernelTab()
    results.append(check(
        kernel._cfg_zram_external_policy.currentText() == "defer"
        and kernel._cfg_cpu_tuning_policy.currentText() == "force"
        and not kernel._cfg_auto_regen.isChecked(),
        "Kernel Autotune editor loads configured v2.4.0 coexistence policies",
    ))
    kernel._raw_cfg.clear()
    kernel._cfg_zram_external_policy.setCurrentText("defer")
    kernel._cfg_cpu_tuning_policy.setCurrentText("off")
    kernel._cfg_auto_regen.setChecked(False)
    kernel._save_config()
    kernel_saved = captured[-1][1]
    results.append(check(
        'ZRAM_EXTERNAL_POLICY="defer"' in kernel_saved
        and 'CPU_TUNING_POLICY="off"' in kernel_saved
        and "AUTO_REGEN=0" in kernel_saved,
        "Kernel Autotune save persists all v2.4.0 coexistence policies",
    ))

del app
if not all(results):
    raise SystemExit(1)

"""Focused tests for live-tuning privileged execution and system settings."""

import importlib.util
import os
from pathlib import Path
from types import SimpleNamespace
import tempfile


ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("griffinhub_main_live_tests", ROOT / "griffinhub.py")
g = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)


def check(condition, message):
    print(("PASS " if condition else "FAIL ") + message)
    return bool(condition)


results = []


# Live tuning privileged commands use the installed stable PolicyKit helper.
with tempfile.TemporaryDirectory(prefix="gh-live-test-") as td:
    helper = Path(td) / "griffinhub-pkexec-helper"
    helper.write_text("#!/bin/sh\nexec \"$@\"\n")
    helper.chmod(0o755)
    g.GT_POLKIT_HELPER_PATH = helper

    captured = {}

    def fake_run(argv, input=None, capture_output=False, timeout=30):
        captured["argv"] = argv
        captured["input"] = input
        return SimpleNamespace(stdout=b"", stderr=b"", returncode=0)

    g.subprocess.run = fake_run
    worker = g.SystemTuneWorker({})
    ok, out = worker._run(["tee", "/proc/sys/vm/swappiness"], root=True, input_text="10\n")
    results.append(check(
        ok and captured["argv"][:3] == ["pkexec", str(helper), "tee"],
        "live tuning privileged writes include the PolicyKit helper",
    ))
    results.append(check(
        captured["input"] == b"10\n",
        "live tuning privileged writes preserve input bytes",
    ))


# ZRAM=0 must deactivate the device and reset it.
worker = g.SystemTuneWorker({})
calls = []


class FakeResetFile:
    def exists(self):
        return True

    def __str__(self):
        return "/sys/block/zram0/reset"


original_path = g.Path
g.Path = lambda p: FakeResetFile() if str(p) == "/sys/block/zram0/reset" else original_path(p)
worker._run = lambda argv, root=False, input_text=None: (
    calls.append((argv, input_text)) or (True, "")
)
results.append(check(worker._setup_zram(0, "zstd"), "ZRAM ratio 0 reports successful disable"))
results.append(check(
    any(argv == ["swapoff", "/dev/zram0"] for argv, _ in calls),
    "ZRAM ratio 0 calls swapoff",
))
results.append(check(
    any(argv == ["tee", "/sys/block/zram0/reset"] and text == "1\n" for argv, text in calls),
    "ZRAM ratio 0 resets /sys/block/zram0",
))
g.Path = original_path


# Network completion requires both TCP congestion and every qdisc write.
worker = g.SystemTuneWorker({})


class FakePresent:
    def exists(self):
        return True


class FakeInterface:
    name = "eth0"

    def __truediv__(self, key):
        return FakePresent()


class FakeNetDir:
    def iterdir(self):
        return [FakeInterface()]


g.Path = lambda p: FakeNetDir() if str(p) == "/sys/class/net" else original_path(p)


def network_run(argv, root=False, input_text=None):
    if argv[0] == "tee":
        return True, ""
    return False, "qdisc failed"


worker._run = network_run
results.append(check(
    not worker._set_net("bbr", "fq"),
    "network apply fails when qdisc application fails",
))
g.Path = original_path


# Packaging metadata and license files stay consistent with the GPLv3 license.
pkg_env = (ROOT / "packaging" / "pkg.env").read_text()
pkgbuild = (ROOT / "packaging" / "PKGBUILD.in").read_text()
spec_file = (ROOT / "packaging" / "griffinhub.spec.in").read_text()
results.append(check(
    'PKG_LICENSE_SPDX="GPL-3.0-only"' in pkg_env,
    "shared packaging metadata declares GPL-3.0-only",
))
results.append(check(
    "license=('GPL-3.0-only')" in pkgbuild,
    "Arch packaging declares GPL-3.0-only",
))
results.append(check(
    "License:        @LICENSE@" in spec_file
    and "/usr/share/licenses/griffinhub/LICENSE" in spec_file,
    "RPM packaging receives the SPDX license and ships the license",
))
results.append(check(
    (ROOT.parent / "LICENSE").is_file(),
    "repository license file is present",
))


if not all(results):
    raise SystemExit(1)

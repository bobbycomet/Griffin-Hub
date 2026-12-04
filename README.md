<div align="center">
<img width="512" height="512" alt="griffinhub" src="https://github.com/user-attachments/assets/8823bd94-b998-4f80-95cf-f8ac89e0f182" />
</div>

# Griffin Hub

**A PyQt6 desktop app for tuning your Linux system and managing your hardware — built to be extended.**

Version 2.1.0 release · Linux (Ubuntu/Debian-focused, KDE Plasma friendly) · Python 3 + PyQt6

Development updates will be in the [changelog](https://github.com/bobbycomet/Griffin-Hub/blob/main/.github/changelog.md)

Check the [WIKI](https://github.com/bobbycomet/Griffin-Hub/wiki) for troubleshooting and more.

---

## What is Griffin Hub?

Griffin Hub is a single desktop application that puts the three things Linux users normally have to do
by hand, process/resource management, kernel tuning, and hardware troubleshooting, behind one
consistent, safe, GUI.

Concretely, it's the front end for two background daemons (**ProcessSentry** and **Kernel Autotune**)
plus a standalone **Hardware Hub** for day-to-day hardware headaches (bad WiFi chips, GPU driver
checks, controller setup), all wrapped in a plugin system so the community can extend any of it
without waiting on a new release.

Everything that needs root (writing to `/etc`, restarting services, installing packages) goes
through `pkexec`. Griffin Hub itself never runs as root — it asks the system to authenticate the
one privileged action it needs, once, and nothing more.

## Why it exists

Griffin Hub grew out of an earlier project (internally, "WinBridge") that tried to be a Wine/Proton
compatibility layer manager. That part of the project didn't pan out — Wine/Proton tooling already
has good dedicated solutions (Lutris, Bottles, ProtonUp-Qt), and trying to reinvent that wheel meant
neglecting the parts of the app that were actually solving a real, underserved problem: **Linux gives
you an enormous amount of low-level tuning power, and almost none of it is reachable without editing
config files by hand and knowing which `sysctl` key does what.**

So the project was stripped down to what was genuinely useful — process throttling, kernel tuning,
and hardware fixes — and rebuilt around a plugin system, so that the parts of Linux tuning too
niche or too hardware-specific to belong in core (an unusual WiFi chip, a distro-specific quirk, a
game-specific tweak) don't need to wait on the maintainer. They can just be a plugin.

## What it does

Griffin Hub is organized around System Tune, Hardware Hub, Griffin Play, plus a Plugins page and Settings:

- **System Tune** — a home for two background daemons that watch and adjust your system live
  (ProcessSentry, Kernel Autotune), plus one-off tuning tools (Steam launch wrappers, live kernel
  tuning) and a Setup tab to install everything needed.
- **Hardware Hub** — direct, no-daemon-required tools for CPU governor control, GPU diagnostics,
  controller setup, and because it's a genuinely awful, common problem on Linux, a WiFi/Ethernet
  chip fix library for the Realtek and Broadcom chipsets that never quite work right out of the box.
  - [Supported drivers](https://github.com/bobbycomet/Griffin-Hub/wiki/Supported-Drivers)
- **Griffin Play** — a library and compatibility helper for Steam games, with game-specific Proton
  recommendations and an adjacent **Game Tweaks** tool for setting up Windows games and their launchers.
- **Plugins** — install, inspect, and run checks/actions contributed by the community, without ever
  leaving the app.
- **Settings** — app-level preferences: notifications, the plugin sandbox, and data paths.

All of it is styled consistently: one card component, one badge component, one button style,
so nothing feels bolted on, regardless of which daemon or subsystem a given screen is talking to.

<img width="1920" height="1080" alt="Screenshot_20261119_112318" src="https://github.com/user-attachments/assets/4b28f462-ca30-403b-9451-cf2ec05e2ee7" />
<img width="1920" height="1080" alt="Screenshot_20261119_112311" src="https://github.com/user-attachments/assets/f257bc1c-e1b1-446a-9dec-213aacc00cfc" />
<img width="1920" height="1080" alt="Screenshot_20261119_112303" src="https://github.com/user-attachments/assets/7210505d-15b3-440d-bd53-d40dc8c32267" />
<img width="1920" height="1080" alt="Screenshot_20261119_112256" src="https://github.com/user-attachments/assets/3b7aaf5a-a64a-43b8-ae8b-231e03bd86b9" />
<img width="1920" height="1080" alt="Screenshot_20261119_112248" src="https://github.com/user-attachments/assets/b048366b-09f3-496e-8562-d6ad65928910" />
<img width="1920" height="1080" alt="Screenshot_20261119_112241" src="https://github.com/user-attachments/assets/947fb4a3-966b-46b3-915f-9662ee6155b9" />
<img width="1920" height="1080" alt="Screenshot_20261119_112231" src="https://github.com/user-attachments/assets/abb2008a-a71b-4ff7-8916-85282bea44af" />
<img width="1920" height="1080" alt="Screenshot_20261119_112223" src="https://github.com/user-attachments/assets/70160102-ec07-404c-ba9c-c5bf5a87b7b4" />
<img width="1920" height="1080" alt="Screenshot_20261119_112215" src="https://github.com/user-attachments/assets/17d1df2f-ce66-414e-ace0-3584f03f4e3c" />
<img width="1920" height="1080" alt="Screenshot_20261119_112158" src="https://github.com/user-attachments/assets/c7b9f56d-6bc6-469f-ba3d-b959483ff8a2" />
<img width="1920" height="1080" alt="Screenshot_20261119_112149" src="https://github.com/user-attachments/assets/c11cd481-ecb9-4ea0-bb61-5c9a2c6806a9" />
<img width="1920" height="1080" alt="Screenshot_20261119_112138" src="https://github.com/user-attachments/assets/6ab851a2-17a7-4076-bae6-3978aa789a2c" />
<img width="1920" height="1080" alt="Screenshot_20261119_112129" src="https://github.com/user-attachments/assets/4f9bb4db-2693-4c57-a2f8-81f642144d10" />
<img width="1920" height="1080" alt="Screenshot_20261119_112114" src="https://github.com/user-attachments/assets/1b711709-959c-4d40-b705-2a90911ed973" />



---

## The tabs, in detail

### Dashboard

The landing page. Five at-a-glance gauges (CPU, RAM, GPU, VRAM, temperature), live status from
ProcessSentry and Kernel Autotune, the two things running in the background that only Griffin Hub
actually knows about, and four simple 60-second history graphs (CPU/RAM/GPU/VRAM). It's deliberately
narrow in scope: no process tree, no network analyzer, no disk analyzer, nothing resembling htop
bundled into the app. It exists to answer one question — *did clicking that button actually do
something* — not to replace a system monitor. GPU/VRAM readings currently support NVIDIA (via
`nvidia-smi`) and AMD (via sysfs); Intel GPU utilization doesn't have a similarly simple one-shot
query, so those gauges show "not available" rather than a number that isn't real.

### System Tune

System Tune is itself a tabbed page. Each tab controls a different piece of the tuning stack:

#### Overview
A dashboard for the System Tune stack as a whole: which of the relevant binaries are actually
installed (`gamemoderun`, `gamescope`, `mangohud`, ProcessSentry, Kernel Autotune), the live status
of both background services, and whether the Steam launch wrapper is currently active. This is the
"is everything wired up correctly" tab. Start here if something else isn't working.

#### Steam Wrappers
Griffin Hub can wrap your Steam launch command with GameMode, gamescope, and MangoHud, combined
into a single generated wrapper script and desktop entry, so you don't have to hand-write launch
options for every game. This tab lets you:
- Toggle GameMode, gamescope, and MangoHud independently
- Set gamescope's internal and output resolution, refresh rate, and toggle FSR/VRR/HDR
- Back up and restore your original `steam.desktop` file before Griffin Hub touches it
- Regenerate the wrapper script at any time as you change settings

Nothing here requires a background daemon; it's a one-time (well, one-time-per-change) script
generation step, applied via `pkexec`.

#### ProcessSentry (3.3.0)
ProcessSentry is a predictive, adaptive process-priority daemon. Instead of a static nice value, it:
- Polls the process table at an adaptive interval (faster under load, slower when idle)
- Throttles (via cgroup v2 + nice/ionice) any process that crosses a CPU/IO/memory threshold
- **Learns** — a process that gets throttled repeatedly accumulates a "habit score," and once that
  score crosses a confidence threshold, ProcessSentry pre-throttles it on the next cycle before it
  even misbehaves again
- Gives each throttled process its own delegated cgroup with configurable CPU quota and CPU/I/O
  weights, falling back to nice/ionice when cgroup controllers aren't available
- Never touches display servers, compositors, audio daemons, or anything it recognizes as a game
  (Steam, Proton, Wine, Lutris, Heroic, Bottles, and their overlays are all explicitly excluded)

This tab is a full live editor for `/etc/process-sentry/config.yaml` — every section of the config
(polling intervals, throttle thresholds, predictive throttling, adaptive learning, cgroup quotas,
exclusion lists, logging, and advanced tuning) has a corresponding form field, so you don't need to
hand-edit YAML to tune it. A raw-YAML box is also available for anything not exposed as a field.
There's also an emergency kill switch that pauses all throttling without stopping the daemon.
The bundled ProcessSentry 3.3.0 config and editor stay aligned, including CPU-count normalization
and the per-process cgroup enable/quota/weight settings.

#### Kernel Autotune *(or Live Tuning — see below)*
Kernel Autotune is a boot-time daemon that detects your hardware (RAM, cores, SSD/NUMA/thermal
presence, GPU) once and applies a matching set of kernel parameters: swappiness, dirty-page ratios,
CPU governor, transparent huge pages, ZRAM/ZSWAP, I/O scheduler (per SSD/HDD), NUMA balancing, and
network congestion control/queueing discipline.

This tab is a full live editor for `/etc/kernel-autotune/config.sh` — **this file is yours to edit**;
every setting it contains has a form field here. Alongside it, `/etc/kernel-autotune/state.json` is
shown as **read-only system info** (detected hardware, last-applied values, last apply status),
it's a snapshot of what the daemon detected and last did, not something you edit directly.
The editor also exposes Kernel Autotune's external-ZRAM policy, CPU-tuning coexistence policy, and
automatic regeneration setting.

> **Griffin Hub shows either "Kernel Autotune" or "Live Tuning" — never both.**
> If Kernel Autotune is installed on your system, you get the full config.sh editor described above.
> If it isn't installed, the tab is replaced with **Live Tuning**: the same categories of settings
> (governor, swappiness, dirty ratios, THP, ZRAM, TCP congestion control, qdisc, I/O scheduler,
> network buffer sizes) applied immediately via `pkexec`, with no persistent config file and no
> daemon required. Either way, you can tune your kernel live from this tab, which underlying
> mechanism you get just depends on what's installed. Installing Kernel Autotune (from the Setup tab)
> swaps you over to the full editor without needing to restart the app.

#### Setup
Installs everything System Tune depends on: the required packages (`gamemode`, `gamescope`,
`mangohud`, `python3-psutil`, `python3-yaml`, plus anything a plugin has added to this list, see
`PLUGINS.md`), the ProcessSentry and Kernel Autotune systemd service files, and adds your user to
the `gamemode` group. This is the tab to run once, on a fresh install, before touching anything else.

### Griffin Play

Griffin Play helps you check and configure Steam games for Linux. It combines a curated game list
with titles found in your installed Steam libraries, lets you search and filter by category, and
shows compatibility status and anti-cheat notes. It uses cached or live ProtonDB ratings where
available, and can show reports from players with similar systems.

For a selected game, **Make it work** applies its suggested Proton version and Steam launch options;
you can preview the changes first, use suggested options from community reports, or launch the game.
You can customize the Proton choice and inspect or restore Steam configuration backups. Native Linux
games are identified so Griffin Play does not unnecessarily force Proton.

Compatibility information is guidance, not a guarantee. A configured Proton prefix or launcher
does not make every game compatible, and anti-cheat support is controlled by each game's developer.
Griffin Play will not bypass a developer block.

### Game Tweaks

Game Tweaks is the other sub-tab under Griffin Play. It sets up a Windows game's own launcher
executable in Wine/Proton: choose a Proton version, create a dedicated prefix, and install a
selection of common Windows components with winetricks. Setup can add the launcher as a non-Steam
game in Steam (recommended) or create a standalone launcher, optionally with an application-menu
entry. It is for a game's launcher—not storefront clients such as Epic Games Store or GOG Galaxy.

The Managed Games page can launch standalone entries, repair a prefix, add components later, or
remove the setup; deleting the prefix is optional. This automates the Wine/Proton setup but cannot
guarantee that a game's launcher, online services, or anti-cheat will work on Linux.

### Hardware Hub

Hardware Hub doesn't depend on any background daemon — everything here is a direct, on-demand action.

- **CPU** — inspect topology and battery/chassis status, and set the CPU governor directly
  (`schedutil`, `performance`, `powersave`, etc.) via `pkexec`.
- **GPU** — vendor/driver detection (NVIDIA/AMD/Intel), Mesa version, RADV status, whether gamescope
  is active, and CUDA/Vulkan tooling install shortcuts.
- **Controllers** — detection and setup help for game controllers.
- **WiFi** — realistically, the single most annoying category of Linux hardware support. This tab
  detects your network chipset and, for the worst-offending Realtek and Broadcom chips, offers a
  one-click DKMS driver fix pulled from community-maintained repos, along with an explanation of
  *why* that chip is problematic and what the fix actually does.

### Plugins

Shows every plugin currently loaded, name, version, author, and trust level, along with any load
warnings, and lets you run the checks and one-click actions that plugins have registered for either
System Tune or Hardware Hub, right from this page. Plugins can `git clone` driver sources (into a
dedicated, user-owned directory — never a system path) as part of a check or action, which is how
community plugins add support for controllers or other hardware that only has an out-of-tree,
build-it-yourself Linux driver. See **PLUGINS.md** for how to write one.

### Settings

App-level preferences: desktop notifications, the plugin sandbox (on by default — see PLUGINS.md for
what this means), the plugin store URL (so you can point it at a private/mirrored index), the cache
directory, and the PolicyKit helper.

**PolicyKit helper.** Every privileged action in Griffin Hub runs through `pkexec`. That works out of
the box for a normal install, but it doesn't for the AppImage build specifically — `pkexec` refuses
to elevate a target that isn't a stable, root-verifiable file, and an AppImage is a user-owned file
that's FUSE-mounted in your session, which doesn't qualify. Settings → PolicyKit → **Install
PolicyKit Helper** installs a tiny helper script to `/usr/local/bin/griffinhub-pkexec-helper` plus a
PolicyKit `.policy` action file, giving `pkexec` a stable target regardless of how Griffin Hub is
packaged, and giving you a properly branded authentication prompt ("Griffin Hub needs to make a
system change") instead of a generic one. It's a one-time, one-click install (itself done via a
single plain `pkexec` call, since installing the helper doesn't have the chicken-and-egg problem the
helper solves for everything after it). Not installing it doesn't break anything — every pkexec call
in the app falls back to calling `pkexec` directly, exactly as it did before this existed.

---

## Command line

Everything except the actual GUI screens is also available headless:

```bash
griffinhub                          # launch the GUI
griffinhub --version

griffinhub plugin list              # installed plugins
griffinhub plugin install <id>      # install from the community store
griffinhub plugin update <id>       # update one plugin
griffinhub plugin update --all      # update everything
griffinhub plugin remove <id>
griffinhub plugin info <id>

griffinhub store search             # browse the community store
griffinhub store search wifi        # search
griffinhub store refresh            # bypass the cache and re-fetch the index

griffinhub settings list
griffinhub settings get plugin_sandbox
griffinhub settings set plugin_sandbox true
```

## Data & config locations

| What | Where |
|---|---|
| Griffin Hub's own data (settings, cache, plugins, logs) | `~/.local/share/griffinhub/` |
| Plugins | `~/.local/share/griffinhub/plugins/` |
| Plugin-cloned driver sources (git clone target) | `~/.local/share/griffinhub/drivers/` |
| Log file | `~/.local/share/griffinhub/logs/griffinhub.log` |
| ProcessSentry config | `/etc/process-sentry/config.yaml` |
| Kernel Autotune config (yours to edit) | `/etc/kernel-autotune/config.sh` |
| Kernel Autotune state (read-only, system info) | `/etc/kernel-autotune/state.json` |
| Kill switch (pauses ProcessSentry without stopping it) | `/etc/no-auto-throttle` |
| PolicyKit helper (optional, Settings → PolicyKit) | `/usr/local/bin/griffinhub-pkexec-helper` |
| PolicyKit action file (optional) | `/usr/share/polkit-1/actions/com.griffinhub.pkexec.policy` |

## Requirements

- Linux with `pkexec` (PolicyKit) available
- Python 3.10+
- `PyQt6` (`pip install PyQt6`)
- `PyYAML` (for the ProcessSentry editor — `pip install pyyaml`)
- Optional: `bubblewrap` (`bwrap`) for full plugin sandbox isolation — Griffin Hub falls back to a
  stripped-down subprocess sandbox if it isn't installed, but bubblewrap is recommended

```bash
python3 griffinhub.py
```

## Building the AppImage

`build-appimage.sh` builds `GriffinHub-1.0.0-x86_64.AppImage` via `appimagetool-x86_64.AppImage`.

```bash
chmod +x build-appimage.sh
./build-appimage.sh                 # bundled Python — self-contained, recommended
./build-appimage.sh --thin          # thin build — relies on the end user's system python3/PyQt6
./build-appimage.sh --clean         # remove build artifacts
```

Needs `griffinhub.py` and `griffinhub.png` next to the script, and either `appimagetool-x86_64.AppImage`
on your `PATH` or `APPIMAGETOOL=/path/to/it` set. The default (bundled) mode copies a full Python
stdlib + interpreter into the AppImage and pip-installs PyQt6/PyYAML into it, so the result runs on a
bare Linux install with no Python setup at all — this is what makes the PolicyKit helper (see Settings,
above) necessary in the first place, since `pkexec` can't elevate the AppImage file itself. `--thin`
skips all that and just calls the system's own `python3` at runtime, producing a much smaller AppImage,
at the cost of requiring `pip install PyQt6 pyyaml` on every machine it runs on.

## Safety notes

- Griffin Hub never runs as root. Every privileged action (writing a config file under `/etc`,
  restarting a service, installing a package) is a single, explicit `pkexec` call — you'll get the
  normal system authentication prompt for each one.
- Community plugins are sandboxed by default and pass through an AST safety scanner before they're
  ever executed — see **PLUGINS.md** for exactly what that means and what it blocks.
- Destructive actions (resetting Kernel Autotune, restoring your original `steam.desktop`) always
  show a confirmation dialog listing exactly what commands will run first.

## Extending Griffin Hub

If there's a hardware quirk or tuning tweak you want that isn't here, you probably don't need to
wait for a new release you can write a plugin. See **[PLUGINS.md](./PLUGINS.md)** for the full
guide, including working examples.

Griffin Hub is licensed under the GPLv3, and forks and derivative projects are welcome.

If you build on Griffin Hub, please:

- Keep the GPLv3 license terms intact.
- Give appropriate credit to the original Griffin Hub project.
- Include a link back to this repository where practical.

If you're building something cool with it, I'd love to hear about it!

## Community and Support

- **Discord:** [Join Here](https://discord.gg/7fEt5W7DPh)
- **Patreon (Beta Builds):** [Patreon](https://www.patreon.com/c/BobbyComet/membership)
- **Support the Griffin Project:** [Ko-fi](https://ko-fi.com/bobby60908)

<div align="center">
  <img src="https://raw.githubusercontent.com/bobbycomet/Appify/main/Griffin-G.png" alt="Griffin Linux" width="15%"/>
  <p><strong>Griffin Linux. Where power meets simplicity.</strong><br/>
  Made with Windows switchers in mind. Built for everyone who wants a better PC.</p>
</div>

The Griffin Hub and Griffin Linux names, logos, and branding are not covered by the GPL license and may not be used to imply endorsement 
or official affiliation without permission. Forks are encouraged, but please rename and rebrand modified versions unless you've 
received permission to use the original branding.

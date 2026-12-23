# Linux x64 Development & Verification Notes (Ashen Core)

`ashen_core` runs cleanly on **Linux x64** with zero changes to the renderer, shaders, or Windows release checks. All Windows lockfiles, `pyproject.toml` pins, and `SOURCE.sha256` remain untouched.

## Tested Environment (Observed)

| Component | Value |
| --- | --- |
| OS | Ubuntu Linux 24.04 x86_64 |
| Python | 3.12 (compatible without Python 3.14 Windows pin) |
| Graphics Device | Mesa Intel(R) Iris(R) Xe Graphics (TGL GT2) |
| OpenGL Version | `4.6 (Core Profile) Mesa 25.2.8-0ubuntu0.24.04.2` |
| Max Texture / Samples | `16384` / `16` |
| Dependencies | `numpy 1.26.4`, `moderngl 5.13.0`, `glcontext 3.1.0`, `Pillow 13.0.0` |

## Quick Linux Run (No Windows Setup Required)

```bash
python3 -m venv .venv-linux
source .venv-linux/bin/activate
pip install -r "Ashen Core/linux-requirements.txt"

PYTHONPATH="Ashen Core/src" python3 "Ashen Core/linux_smoke.py" --output-dir /tmp/ashen-linux-out
```

Render a still or sequence directly:

```bash
PYTHONPATH="Ashen Core/src" python3 -m ashen_core render meridian --time 2.5 --output meridian.png
PYTHONPATH="Ashen Core/src" python3 -m ashen_core sequence meridian --frames 120 --fps 24 --width 1280 --height 720 --output frames/
```

## Observed Verification Results

- `python3 -m unittest discover -s tests -v` (in `Ashen Core/`): **12/12 `ok`** in `1.434s`
  - `DataTests`: `test_invalid_inputs`, `test_metric_bounds_and_winding`, `test_transform`
  - `RenderTests`: `test_all_installed_examples`, `test_camera_and_material_edit`, `test_png_sequence_clock`, `test_reflection_tracks_actual_world`, `test_shadow_and_repeat`
  - `ReceiverShadowTests`: `test_lit_floor_and_cast_contact`, `test_smooth_trough_facet_joins`, `test_thin_casters_and_open_gap`, `test_tilted_receiver_in_moving_camera`
- `python3 -m unittest test_ordered.py -v`: **3/3 `ok`** in `0.390s`
- `sequence meridian --frames 120 --fps 24 --width 1280 --height 720`: **120 ordered `frame_%06d.png` frames** rendered cleanly in `~58s` (`~0.48s/frame`), encoded to `1,949,336`-byte H.264 MP4 (`5.000s`, `ffmpeg -v error -xerror` `DECODE_OK`).

## What Was Not Tested on Linux

- The Windows-specific launcher/setup (`safe_setup.py`, `recover_python.ps1`, `windows-*.lock`)
- The separate `Ashen Bridge` release kit (not downloaded)
- `test_first_shot.py` Windows kit integrity assertions

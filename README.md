# manim in the browser

[3b1b/manim](https://github.com/3b1b/manim) running on the browser's main thread: CPython compiled
to WebAssembly, rendering with WebGPU. Needs a browser with WebGPU and JSPI.

**Demo: https://alex-placet.github.io/manim-wasm-demo/**

The binaries are builds of [emscripten-forge](https://github.com/emscripten-forge/recipes) recipes,
some not merged yet. They include third-party software under its own licences, among others:

| Component | Licence | Source |
|---|---|---|
| FFmpeg (in PyAV), built with `--enable-gpl --enable-version3` | GPL-3.0-or-later | https://ffmpeg.org |
| PyAV | BSD-3-Clause | https://github.com/PyAV-Org/PyAV |
| manim | MIT | https://github.com/3b1b/manim |
| GLib, Pango (patched for wasm) | LGPL-2.1-or-later | https://gitlab.gnome.org/GNOME |
| CPython | PSF-2.0 | https://www.python.org |
| wgpu-py | BSD-2-Clause | https://github.com/pygfx/wgpu-py |
| Skia (skia-pathops) | BSD-3-Clause | https://github.com/fonttools/skia-pathops |
| NumPy, SciPy, OpenBLAS | BSD-3-Clause | https://numpy.org https://scipy.org https://www.openblas.net |
| DejaVu fonts | Bitstream Vera | https://dejavu-fonts.github.io |

Each Python package's licence file is inside `site.zip`, under `site-packages/*.dist-info`.

# OGRE Cylinder Sandbox

A slightly richer OGRE sample that procedurally builds a 3D cylinder, animates it, and lets you tweak geometry in real time. The project is split into focused components to mirror a small, “standard” C++ application layout.

## Features
- Procedural cylinder mesh generation (sides + caps) in `CylinderMesh`.
- Runtime parameter edits: radius, height, segment count, wireframe toggle, auto-spin toggle, random tint.
- Simple bobbing + spin animation to keep the mesh lively.
- HUD overlay showing live parameters and controls.
- Clean separation: app bootstrap, material helpers, controller, mesh builder.

## Controls
- `Q`/`E` — Increase/decrease radius  
- `W`/`S` — Increase/decrease height  
- `A`/`D` — Increase/decrease segment count (clamped to >= 3)  
- `R` — Toggle wireframe  
- `Space` — Toggle auto-spin  
- `C` — Randomize diffuse color  
- `Esc` — Quit

## Build & Run
Prereqs: CMake 3.14+, OGRE with Bites, RTShaderSystem, Overlay components available (e.g., `brew install ogre` on macOS).

```bash
mkdir -p build
cd build
cmake ..          # set OGRE_DIR if CMake cannot find OGREConfig.cmake
cmake --build .
./cylinder
```

## File Map
- `CMakeLists.txt` — Build config.
- `src/main.cpp` — Entry point.
- `src/App.h/.cpp` — Application bootstrap, scene setup, input + frame handling, HUD wiring.
- `src/CylinderMesh.h/.cpp` — Procedural mesh construction algorithm (ManualObject -> Mesh).
- `src/CylinderController.h/.cpp` — Animations, live parameter changes, mesh rebuilds, wireframe mode.
- `src/MaterialUtils.h/.cpp` — Default material creation and tinting helper.

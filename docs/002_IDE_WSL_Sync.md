# Dev Journal 002: IDE and WSL Environment Sync
**Date:** March 4, 2026

## Objective
Resolve the "Two Computers" pathing conflict between the Windows-based VS Code interface and the Linux-native (WSL) Python virtual environment.

## The Friction
VS Code's Python extension failed to recognize the `env_soundscrape_wsl` environment, marking it as "(broken)" and throwing an `ImportError` for installed packages (like `fastapi`), even though the Uvicorn server ran perfectly via the terminal.

## The Paradigm Shift & Fix
The error occurs because VS Code's internal brain (Pylance) defaults to Windows pathing rules (looking for `Scripts/python.exe`) while the virtual environment is built on Linux architecture (using `bin/python`). 

**Standard Resolution Protocol:**
1. **Native WSL Connection (The Primary Fix):** Force VS Code to operate entirely within the Linux subsystem by clicking the bottom-left remote indicator and selecting "Connect to WSL" (or by running `code .` directly from the active Ubuntu terminal).
2. **Manual Path Override (The Fallback):** If auto-detect fails within WSL, bypass the dropdown menu. Use `Ctrl + Shift + P` -> `Python: Select Interpreter` -> `Enter interpreter path...` -> and explicitly point it to the native Linux executable at `env_soundscrape_wsl/bin/python`.
# Dev Journal 001: WSL Environment & Application Logger
**Date:** March 3, 2026

## Objective
Establish an isolated Linux runtime environment (WSL) for the SoundScrape FastAPI backend and build an enterprise-grade logging system to track application state.

## Architecture Decisions
1. **The "Two Computers" Model (WSL):** - Deployed a native Python 3.12 virtual environment inside Ubuntu WSL instead of Windows.
   - *Why:* Guarantees production parity. When deployed to an AWS cloud server, the environment will behave exactly as it does locally.
2. **Rotating File Handler:**
   - Engineered the logger to output to both standard console (for dev viewing) and `logs/app.log` (for permanent record).
   - Implemented a 5MB rotation limit with 3 backups.
   - *Why:* Prevents server RAM crashes caused by infinitely growing log files over months of 24/7 uptime.
3. **Dynamic Pathing:**
   - Used `pathlib` to dynamically resolve the root directory instead of hardcoding absolute paths.
   - *Why:* Ensures the application doesn't throw `FileNotFoundError` when cloned to a new machine or cloud server.

## Boot Sequence Verification
FastAPI and Uvicorn successfully installed. Root `/ping` route responds with `200 OK` and generates an `INFO` log in the console. The base engine is breathing.
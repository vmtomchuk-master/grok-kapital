# Magnitude — Running Large Models with NVMe

Practical notes on using the Magnitude engine for local agents on hardware with limited GPU VRAM (e.g. 2017 iMac with ~4 GB VRAM + 64 GB RAM).

## What it is

Magnitude is an open-source (Apache 2.0) Rust engine that treats fast NVMe storage as an extension of memory for large language models.

Instead of requiring the entire model to fit in VRAM, it:
- Keeps frequently used ("hot") parameters in GPU/RAM
- Streams the rest from NVMe
- Prefetches upcoming weights while the GPU is computing
- Works on Mac, NVIDIA, AMD, and CPU-only setups

Source: https://github.com/magnitudedev/magnitude

## Why it matters for Kapital OS

On older or weaker hardware it may allow running larger local models than usual for specialist agents (Scout, Economist, etc.), while still applying the same capital-protection and verification rules.

## Realistic expectations on 2017-class Mac

- Success depends heavily on SSD speed.
- Even if it runs, token/s will be lower than on modern hardware.
- Best used for non-interactive or batch specialist tasks, not real-time chat.
- Still apply `imac-2017-constraints` and `token-discipline` skills.

## Suggested experiment

1. Install Magnitude (desktop or CLI).
2. Let it benchmark the machine.
3. Try a 7B–13B model first (not 180B).
4. Measure tokens/s and stability on a narrow Kapital OS task (e.g. opportunity scorecard).
5. Compare against Ollama / llama.cpp on the same task.

## Integration idea

Use Magnitude as an optional local backend for specialist agents when the task is narrow and checkable, while keeping the Critic on a stronger model or fresh context.

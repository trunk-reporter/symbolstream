# AGENTS.md

This file provides guidance to Codex and other coding agents when working in `symbolstream`.

## What This Project Is

Trunk Recorder plugin and receiver tooling for streaming raw voice codec symbols over TCP or UDP using the SymbolStream Protocol.

## Core Files

- `SPEC.md` — protocol definition.
- `symbolstream_recv.py` — reference/debug receiver.
- `README.md` — plugin setup and examples.

## Change Guidance

- Preserve compatibility with both JSON and binary frame modes.
- Prefer RAII ownership for sockets and stream state in C++ changes.
- Clear global or static stream configuration on parse/restart paths to avoid duplicate streams.
- Add receiver/parser coverage for reconnects and truncated payloads when changing framing behavior.

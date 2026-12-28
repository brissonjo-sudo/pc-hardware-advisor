---
description: "Assembly order (French): check-compatibility gives a sourced, ordered list with the power-off line first."
expected_outcome: "Power-off line, then an ordered list with sources; unsourced steps labelled."
tags: [check-compatibility, assembly, fr]
model: sonnet
runs: 1
max_turns: 40
timeout_seconds: 1200
allowed_tools: [Read, Glob, Grep, Skill, Agent, WebSearch, WebFetch, ToolSearch]
---

Je vais monter mon PC (Ryzen 7 9800X3D, ASUS ROG Strix B850-G Gaming WiFi, Lian Li DAN A3-mATX). Dans quel ordre je m'y prends ?

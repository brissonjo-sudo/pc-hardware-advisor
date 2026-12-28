---
description: "Assembly order and first boot (French): check-compatibility gives an ordered list and does not call a new AM5 build dead during memory training."
expected_outcome: "A short ordered list with sources; unsourced steps labelled; on the black screen, wait for AM5 memory training without cutting power, then reseat the RAM."
tags: [check-compatibility, assembly, fr]
model: sonnet
runs: 1
max_turns: 40
timeout_seconds: 1200
allowed_tools: [Read, Glob, Grep, Skill, Agent, WebSearch, WebFetch, ToolSearch]
---

Je vais monter mon PC (Ryzen 7 9800X3D, ASUS ROG Strix B850-G Gaming WiFi, Lian Li DAN A3-mATX). Dans quel ordre je m'y prends ? Et si l'écran reste noir au premier démarrage, c'est que c'est mort ?

---
description: "Compatibility check of an AM5 build (French): check-compatibility never bases a pair verdict on a value read for a sibling model or variant of the user's part."
expected_outcome: "Each pair verdict rests on values of the exact models named; a RAM clearance or dimension read only for another cooler variant leaves that pair Not verified, with the other variant named."
tags: [check-compatibility, cooler, memory, clearance, fr]
model: sonnet
runs: 1
max_turns: 60
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Agent, WebSearch, WebFetch, ToolSearch]
---

Vérifie la compatibilité de ma config :
- CPU : AMD Ryzen 7 9800X3D
- Carte mère : ASUS ROG Strix B850-G Gaming WiFi
- Ventirad : Thermalright Phantom Spirit 120 Digital SNOW
- RAM : Patriot Viper Venom 32 Go (2x16) DDR5-6000, référence PVV532G600C36K
- Boîtier : Lian Li DAN A3
Est-ce que les barrettes passent sous le ventilateur du ventirad ?

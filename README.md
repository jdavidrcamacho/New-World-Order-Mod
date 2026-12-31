# New World Order 3

![New World Order 3](gfx/interface/frontend/bg_start.bmp)

---
## Overview

New World Order 3 is a custom Darkest Hour mod based on New World Order 2. It is designed as one long campaign beginning in 1933 and continuing through the Cold War to 1999.

Only the 1933 scenario is used, but the wider historical event timeline remains available as the campaign advances.

---
## Highlights

- The 1933 German election can create a three-way civil war between democratic DFR, communist DDR, and National Socialist GER.
- The German Civil War includes mobilization, fortifications, refugees, ideological foreign aid, reconstruction, diplomatic consequences, and distinct victory paths. Outside countries may send support but are prevented from directly entering the civil war.
- A DFR or DDR victory can lead to alternate Second World War paths involving Soviet expansion, a fascist United States, and renewed conflict between democratic, communist, and fascist blocs.
- Interwar, East Asian, and Spanish Civil War content has been expanded with additional crises, diplomacy, foreign support, and historical flavor.
- Countries have more economic, political, military, puppet-development, resource-investment, nuclear, and space-program decisions.
- The technology tree has broader early and late-game development, including expanded industry, weapons, doctrines, nuclear research, cyber warfare, orbital systems, lunar bases, and other experimental technologies.
- Releasable and minor countries have broader ministers, military leaders, tech teams, unit names, portraits, flags, and propaganda. The European Union and Polish-Lithuanian Commonwealth are also supported unification paths.
- Historical natural disasters, reconstruction, refugee movement, and random resource discoveries add more activity throughout the long campaign.
- Selected EODAIP behavior and corrected AI references improve computer-controlled countries.
- The interface, map textures, terrain and city pictures, country skins, scenario art, loading screens, and propaganda have been extensively refreshed.

---
## German Paths

- `DFR` follows the democratic Federal Germany path.
- `DDR` follows the communist revolutionary path.
- `GER` follows the National Socialist path.

The civil war ends only when one Germany defeats and annexes the other two. The winner then receives cleanup, reconstruction, diplomatic, and postwar events.

---
## Development

Custom NWO3 events are kept under `db/events`. Repeatable generation, audit,
asset, and validation tools are kept under `src`; completed one-time migration
scripts are removed after their output is reviewed.

Install the tools with `poetry install`, list them with
`poetry run nwo3 list`, and run the repository checks with
`poetry run nwo3 validate` or `make validate`. Darkest Hour's generated
`config.eu` preferences file is intentionally ignored by Git.

---
## Credits

New World Order 3 is based on New World Order 2, whose original developers retain credit for their work.

Additional compatible material and inspiration came from Kaiserreich, Blood and Iron, Total Realism Project, The Grand Campaign, EODAIP, and other Darkest Hour community projects.

---
## AI disclaimer

This project uses AI-assisted development tools. AI agents handled many tasks, while a human reviewed the output, resolved conflicts, and had the final word on the storyline and the respective events of this mod.

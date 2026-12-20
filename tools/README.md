# Monster Mash tools

[Print the GM and Soul cards](../game-aids/) or regenerate them from this
directory with `python ../game-aids/generate.py --check` after setup.

[Generate a monster deck](#generate-a-monster-deck) from the bundled SRD
examples or use your own Markdown files for personal play.

Run the commands below from the `tools/` directory of your clone.
This release includes the Soul card, six GM cards and a single-encounter simulator.
See [monster cards](../monster-cards/) for the complete printable SRD deck.

## Using the cards

Read CR (Challenge Rating) on plum and PR (Possession Rank) on gold. The Wolf
has CR 1/4 and PR 2. The Brown Bear has CR 1 and PR 4.
Use the monster’s PR for play. The Soul card records current PR and last PR in Limbo.
The printed target PR minus the incoming soul’s PR determines the table column.

The GM decides when combat ends. Finish attacks and effects. Resolve or expire all claims before resetting each
positive Limbo die to 6. Pause the countdown until the next combat.
A brief retreat gives no reset. A soul at zero needs a shrine. Linger
remains limited to one attempt per death across all encounters.

Spend Limbo turns immediately by reducing the d6. No combat turns pass.
When the killer declares binding, the fallen player may spend 2 on Reach
before the roll. The killer rolls immediately with advantage if Reach was
used. Neither requires an action, bonus action or reaction. Resolve the
roll before checking for zero. See [Limbo timing](../game-aids/README.md#spending-turns-in-limbo).

At a functioning shrine, take volunteers outside combat before drawing.
Use the lowest surviving PR minus two, minimum zero, once for the group.
If the deck lacks an eligible body, step down to the first available CR.
Draw independently for each return at that CR. Use actual PR and full HP.
The GM determines shrine locations. No ability-specific adjustments are applied.

## Kubuntu quick start

Use Python 3.11–3.14. Create a separate virtual environment for each checkout.
If required, install the prerequisites with
`sudo apt install python3-venv git g++`. The pip step needs internet access.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -v
python build.py --check
python inventory.py examples
```

The tools write PDFs and numbered 144 dpi previews to the nested `build/`
directory (`tools/build/` from the repository root). A successful check prints
three matches covering fourteen pages. It compares rasterised pages, so date stamps and PDF
metadata do not matter. If the renderer on another platform produces minor differences,
inspect the previews alongside reference/. Use `python build.py` for deliberate design
changes. Do not replace the reference PDFs to silence a failure.

To resume later, activate the environment again with `source .venv/bin/activate`.
The virtual environment and build outputs are local to your checkout.

## Generate a monster deck

Run these commands from `tools/` after the quick start. For an existing
environment, rerun `python -m pip install -r requirements.txt` to add PyYAML.

### Bundled SRD 5.1 cards

```bash
python generate_cards.py
```

Print `build/srd-cards/SRD-5.1.pdf` at actual size on A5 paper, duplex, flipping
on the long edge. The directory also contains individual PDFs. Rat, Wolf and
Brown Bear use the reviewed layouts. Giant Rat uses the bundled Markdown
fixture, checked against the reviewed version before rendering. No other
files are scanned. The reverse lists the full SRD credit and the changes made
for Monster Mash under “Attribution:” in 8 pt type. Choose a fresh folder with `--out build/another-deck`
for a repeat run. Existing folders are never overwritten.

### Personal use only, including non-SRD material

Keep your own source files outside the repository. Supply one or more local
files in print order and a new output folder outside this checkout.

```bash
python generate_cards.py --personal-use-only "$HOME/monsters/one.md" "$HOME/monsters/two.md" \
    --out "$HOME/monster-decks/session-01"
```

Use only material you have permission to use. Keep these inputs and outputs
private. The command works offline and does not check licences. Personal files
carry the 8 pt footer “Non-SRD, for personal use only” on every face.
An exact copy of the reviewed Giant Rat keeps its SRD attribution and a
personal-use footer. A source label alone does not qualify an entry as SRD.
Print `Personal-use-only.pdf` for the whole deck or use the numbered PDFs.

Follow [the example](examples/giant-rat.md). Use YAML between two `---`
lines with name, challenge (e.g. `1/8 (25 XP)`), armor_class, hit_points,
speed and six ability scores (str, dex, con, int, wis, cha). Include the
source when available. For an italic description below the name on face 1A,
add a short line to the YAML, for example `description: "A small grey shape darts under the door."`
Keep it to one printed line. The generator flags text that would need to
shrink below 10 pt. If omitted, an exact name match uses the original
flavour text in `descriptions.json`. Other names leave the line out. This
name match has no effect on SRD status.

Use simple text values. The renderer skips tags and
layout, and prints extra scalar fields. Write rules as separate paragraphs
with `**Name.**` titles and section headings such as `### Actions`.
This is a limited Markdown format. Tables and other rich formatting are
not interpreted. Review the result before play. If a paragraph cannot fit
or a monster exceeds four faces, the command reports the problem and leaves
the deck unbuilt.

## Simulation and saved results

Read arena/Encounter-Results.md immediately, without installing anything.
arena/cells.csv has per-configuration aggregate results and seeds, not individual
fight logs. arena/summary.csv applies the d20 formation weights. See arena/README.md
for the outcome definitions. The recorded study covers 68 selected melee profiles,
party CR 0 through 5 and enemy CR through 7. It cannot establish balance for spellcasters,
other targeting policies or a sequence of encounters. GM 1A and 3A quote selected results.

The simulator uses 62 profiles extracted directly from SRD 5.1.
[Verify or rebuild them](arena/README.md#data) with the official PDF.
Its comparison files are in [arena/srd/](arena/srd/Encounter-Results.md).
The historical 68-profile results above remain unchanged.

```bash
python simulate.py          # 77,400 fights in build/smoke/
python simulate.py --full   # 7,740,000 fights in build/full/ plus a byte comparison
```

Neither command changes the archived results. The full comparison is strict. Different
C++ standard libraries may produce different draws even with the same seeds. A mismatch
is reported and the fresh outputs remain available for inspection. The small run is for
checking installation, not estimating balance. The saved profiles are sufficient for both runs.

## Optional Markdown inventory

To inspect a separate collection of creature Markdown files, substitute
your own directory below. This utility is independent of the simulator.

```bash
mkdir -p build
python inventory.py "$HOME/monsters" > build/inventory.csv
head -n 11 build/inventory.csv
```

The inventory ignores delimited front matter and estimates body length, including
headings. It does not validate YAML or predict exact page fit. Counts that include stat
blocks are not directly comparable. Review flagged files separately.
The hand-written example in examples/ is an adapted SRD 5.1 test fixture, not an
upstream schema guarantee. See SOURCES.md before sharing generated material.

## GM reference order

| Card | Front | Reverse |
|---|---|---|
| 1 | Purpose and difficulty | Objectives and environmental puzzles |
| 2 | Routine d20 roll | Composition by CR and party XP |
| 3 | Enemy targeting and morale | Recovery, binding and shrine return |
| 4 | Obstacle and observable clue (d12) | Three physical puzzles |
| 5 | Complication and stakes (d12) | Three social dilemmas |
| 6 | Objective and success condition (d8) | Three sensory and spiritual encounters |

The optional d12 purpose roll and d6 behaviours are playtest proposals. The simulator
uses the d20 routine table for the standard comparison. Use the Soul card to resolve
last-hit claims. The GM controls shrine placement.

## Generating non-combat scenes

Lay 4A, 5A and 6A side by side. Roll in order or pick entries. Choose a trait from
a current body and an alternative that uses the surroundings. Show the clue before
asking for action. Agree what failure costs. If the players have a convincing solution,
let it work. The reverse sides can also be run as standalone scenes.

Run these from `tools/` with Python 3. No third-party packages are needed.

```bash
python roll_scene.py           # random scene
python roll_scene.py 3 2 8     # the furnace delivery on 6A
python roll_scene.py --seed 42 # repeatable sequence of three rolls
```

The roller and PDF share noncombat.json. The 1,152 roll combinations are prompts.
If two entries overlap, apply the second to another traveller or choose again.
The Broken Shrine on 6B offers an optional pause to the combat countdown
inside its ring. Only resume on exit during combat. Pay power costs immediately. Omit that effect to keep the usual countdown. The GM chooses shrine locations.
The combat study does not evaluate these encounters.

## Printing

Print portrait at actual size, duplex, long-edge binding. Each consecutive page pair
is one card. No bleed, imposition or crop marks are
included. Check margins and alignment on one test sheet before a full print run.

## Project map

- prototypes/ contains three ReportLab layouts and the shared ranks.py module.
- `reference/` contains the reviewed PDFs. Generated files go in the nested
  `build/` folder.
- fonts/ contains the typefaces and both OFL licences.
- inventory.py and examples/ support local data exploration.

## Licensing

Monster Mash game content is available under [CC BY 4.0](../LICENSE).
The software, including the generators, uses [GNU GPL v3](../tools/LICENSE).
See [attribution and reuse](../ATTRIBUTION.md) for credits and exceptions.

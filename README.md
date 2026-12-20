# Monster Mash — A Fifth-Edition Monster Possession Campaign

You’re a rat. You’ve just killed a wolf. You could take its body and run
down the sentry. You could give a fallen friend a chance to come back
as the wolf. Or you could stay a rat. Someone still has to get under
that door.

**Monster Mash** is an unofficial homebrew campaign for four players and
a game master (GM). It’s compatible with the 2014 fifth-edition rules.
You play a soul whose abilities change with each body you possess.

**Monster Mash keeps play simple.** You don’t collect experience points
(XP) or level up. Your monster card serves as your character sheet, with
the creature’s stat block, attacks and special abilities ready to use.
If you possess the wolf, swap your Rat card for the Wolf card, note your
new hit points and Possession Rank, and carry on playing.

<p align="center">
  <a href="Monster-Mash-Handbook.pdf"><img src="images/handbook.jpg" width="31%" alt="Monster Mash handbook cover with a gold and purple moth"></a>
  <a href="Monster-Mash-Handbook.pdf#page=7"><img src="images/borrowed-bodies.jpg" width="31%" alt="Players — Borrowed Bodies, page 7. A small reptilian creature faces a stone giant."></a>
  <a href="Monster-Mash-Handbook.pdf#page=37"><img src="images/last-bell.jpg" width="31%" alt="The Last Bell, page 37. A bronze bell swings above flooded steps."></a>
</p>

[Read the handbook](Monster-Mash-Handbook.pdf) · [Browse the monsters](monster-cards/) · [Print the game aids](game-aids/Monster-Mash-Game-Aids-A5.pdf)

## How possession works

Each player names a soul and draws a random creature of **Challenge Rating
(CR) 0**. You still roll initiative, make attacks and attempt ability checks
as usual. What changes is the choice you face when you land a killing blow.

- **Possess.** Roll to enter the creature’s body. On success, take its
  statistics and abilities. Your old body stays behind and no soul can claim it.
- **Bind.** Keep your body and roll to bring an ally back from Limbo in
  the fallen creature’s body.
- **Pass.** Keep your body and let the opportunity go.

Only the killer can choose. Decide before your next turn ends or when
combat ends, whichever comes first. A critical killing blow ruins the body.
The cards show both CR and **Possession Rank (PR)**. The GM uses CR to
plan encounters. The difference in PR between bodies sets the difficulty
of possession or binding.

You can move up or down in CR. A wolf’s bite might win a fight, but a
CR 0 hawk can carry a message across a ravine. What will the party need
on the other side?

### When a body dies

Your soul enters **Limbo**. You can still talk to your companions by
telepathy. A six-sided die tracks the time you have left. Spend it to
help an ally, hinder an enemy or improve your chance of being rescued.
If time runs out, you’ll need a shrine.

<details>
<summary>Death, rescue and the end of combat</summary>

At 0 HP, apply survival traits first. A melee knockout leaves the soul
bound. Otherwise the body dies without death saves.

[Spending turns in Limbo](game-aids/README.md#spending-turns-in-limbo)
reduces the die immediately. Reach costs two turns. The killer rolls
binding with advantage straight away, even if Reach spends your last
two turns. Resolve the roll before checking for zero.

When the GM ends combat, finish attacks and effects. Resolve or expire
every claim before resetting any dice. Reset each active Limbo die above
zero to 6 and pause until the next fight. A brief retreat gives no reset.
Linger remains limited to one attempt per death.

</details>

## Run your first session

Start with **The Last Bell** on pages 37–40 of the [handbook](Monster-Mash-Handbook.pdf).
The river is rising, the bell keeper is stranded and the shrine is dark.
Can four small creatures get the keeper home before the water takes them?

1. **Introduce the game.** Read pages 3–6 together for an example of play.
   Players can turn to page 7 for the soul rules. The GM chapter starts
   on page 17, with a quick guide to procedures on page 18.
2. **Deal the bodies.** Shuffle the [Rat](monster-cards/cards/CR-0/rat-CR-0.pdf),
   [Weasel](monster-cards/cards/CR-0/weasel-CR-0.pdf),
   [Hawk](monster-cards/cards/CR-0/hawk-CR-0.pdf) and
   [Crab](monster-cards/cards/CR-0/crab-CR-0.pdf). Deal one to each player.
   Keep the [Giant Rat](monster-cards/cards/CR-1_8/giant-rat-CR-1_8.pdf)
   handy for the sluice gate.
3. **Give each player a [Soul card](game-aids/Soul-Card-A5.pdf)**, a pencil
   and a d6 for Limbo. Bring a set of polyhedral dice and a few counters.

All the PDFs are ready to use without installing software. Print the A5
cards at actual size, double-sided, flipping on the long edge.

| At the table | Where to find it |
| --- | --- |
| 319 SRD 5.1 creature and NPC stat blocks | [Complete deck](monster-cards/Monster-Mash-SRD-5.1-A5.pdf) · [Individual cards by CR](monster-cards/cards/) · [Index](monster-cards/index.csv) |
| Six GM cards and one Soul card | [Complete set](game-aids/Monster-Mash-Game-Aids-A5.pdf) · [Individual game aids](game-aids/) |
| Encounters, tactics and recovery | [GM cards 1–3](game-aids/GM-Cards-A5.pdf) |
| Exploration, puzzles and social encounters | [GM cards 4–6](game-aids/GM-Noncombat-A5.pdf) |

Page 42 of the handbook links to all six GM cards. Print pages 43–54
if you only need the GM set.

## The Vessel

Four monsters wake beneath a sun that never sets. All four remember
watching it set. In the village of Sill, their first job is to help the
locals discourage adventurers.

**GM only — contains campaign spoilers.** [The Vessel campaign guide](The-Vessel-Campaign-Guide.pdf)
is a 77-page A5 playtest edition for four players and a GM. It includes
a six-act campaign outline, a complete opening adventure, maps and an
optional expedition into a flooded archive.

Use the handbook rules with one change at the start. Shuffle the six
**CR 1/4** starting bodies and deal one to each player at full HP and
**PR 2**. Keep the CR 0 bodies for shrine returns.

- Begin with *How to run The Vessel* on page 4. The opening adventure,
  *The Door Committee*, starts on page 33.
- Print pages 71–72 single-sided for the body slips and page 74 for
  the player handout. Keep the matching monster cards handy.

## What’s in `tools/`?

The [tools directory](tools/) contains the programs, data and layouts
used to create the cards, roll scenes and test encounters.

| Task | Files and purpose |
| --- | --- |
| Generate monster cards | [generate_cards.py](tools/generate_cards.py) builds a four-creature SRD sample deck. [build_examples.py](tools/build_examples.py) supplies the layouts and [descriptions.json](tools/descriptions.json) contains the creature sketches. |
| Rebuild the game aids | [build.py](tools/build.py) renders the [card layouts](tools/prototypes/) and can compare them with the [reference PDFs](tools/reference/). [game-aids/generate.py](game-aids/generate.py) assembles the individual cards and complete set. |
| Create a scene | [roll_scene.py](tools/roll_scene.py) combines an obstacle, a complication and an objective from the [same tables](tools/noncombat.json) as GM cards 4–6. |
| Explore encounter balance | [simulate.py](tools/simulate.py) runs the C++ combat simulator in [arena/](tools/arena/). [Verify the 62 profiles](tools/arena/README.md#data) against the official SRD 5.1 PDF. Compare the [historical study](tools/arena/Encounter-Results.md) with the [SRD results](tools/arena/srd/Encounter-Results.md). |
| Inspect local creature files | [inventory.py](tools/inventory.py) lists Markdown files by approximate length. Try it on the [bundled example](tools/examples/). |

### Try a scene

From the repository root, run the following with Python 3. No additional
packages are needed.

```bash
python3 tools/roll_scene.py 3 2 8
```

These rolls give the party a living thing to transport, extreme heat or
cold, and a fragile object to carry as well. Try a seedling in a glass
bell crossing a furnace. A red dragon can take the heat. Can the roots? See the worked example on page 35 of the handbook.

Omit the three numbers for a random scene.

### Build and test

Follow the [setup guide](tools/README.md) or run these commands from the
repository root on Linux or macOS. On Ubuntu, install `python3-venv` first
if needed.

```bash
cd tools
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -v
python build.py --check
python ../game-aids/generate.py --check
python generate_cards.py
```

The generated PDFs go into `tools/build/` and `game-aids/build/`.
For another monster deck, choose a fresh output directory. The
[generation guide](tools/README.md#generate-a-monster-deck) also explains
the personal-use option for your own local files.

In a new terminal, run `source .venv/bin/activate` from `tools/` to reuse
the environment. The optional simulator requires g++ with C++17 support.
Run `python simulate.py` from that directory for a short installation check.

## Contributing

Keep source files, tests, examples, fonts and their licences together.
Use the simulation wrapper to protect the archived results. Keep generated
builds out of version control and non-SRD monster materials outside the
checkout. Record new Python dependencies in
[requirements.txt](tools/requirements.txt).

## Attribution

Monster Mash is an independent, unofficial project and is not affiliated
with or endorsed by any game publisher.

Monster Mash, by the Monster Mash contributors, is available under the
[Creative Commons Attribution 4.0 International licence](https://creativecommons.org/licenses/by/4.0/).
You can share and adapt the game content, including commercially.
Credit the contributors, link to the licence and indicate any changes.
See the [licence text](LICENSE) and [attribution and reuse guide](ATTRIBUTION.md).

This work includes material taken from the System Reference Document 5.1 (“SRD 5.1”) by Wizards of the Coast LLC and available at https://dnd.wizards.com/resources/systems-reference-document. The SRD 5.1 is licensed under the Creative Commons Attribution 4.0 International License available at https://creativecommons.org/licenses/by/4.0/legalcode.

The handbook adapts rules and creature text for worked examples.
*The Vessel* summarises SRD stat blocks and adds Possession Ranks. The
monster cards reformat stat blocks and add descriptions, Possession Ranks
and navigation. See [sources and scope](tools/SOURCES.md) for details.

The software in `tools/` and `game-aids/generate.py` is licensed under
[GNU GPL v3](tools/LICENSE). [Lato](tools/fonts/lato/OFL.txt) and
[Playfair Display](tools/fonts/playfair-display/OFL.txt) retain their
SIL Open Font Licences.

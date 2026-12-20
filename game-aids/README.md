# GM and player cards

[Print the complete set](Monster-Mash-Game-Aids-A5.pdf) · [Combat](GM-Cards-A5.pdf) · [Non-combat](GM-Noncombat-A5.pdf) · [Player Soul card](Soul-Card-A5.pdf)

Print at actual size on A5 portrait paper, double-sided, flipping on the long
edge. The complete set uses seven sheets. Print extra copies of the Soul card
so each player has one.

| Card | Front | Back | Deck pages |
|---|---|---|---|
| [GM 1](GM-1-Encounter-A5.pdf) | Choose the encounter | Give the fight a purpose | 1–2 |
| [GM 2](GM-2-Composition-A5.pdf) | Routine encounter | CR lookup | 3–4 |
| [GM 3](GM-3-Recovery-A5.pdf) | Enemy behaviour | Rescue and return | 5–6 |
| [GM 4](GM-4-Obstacle-A5.pdf) | Obstacle | Physical puzzles | 7–8 |
| [GM 5](GM-5-Complication-A5.pdf) | Complication | Social dilemmas | 9–10 |
| [GM 6](GM-6-Objective-A5.pdf) | Objective | Senses and souls | 11–12 |
| [Soul](Soul-Card-A5.pdf) | Possession and binding | Limbo and shrine returns | 13–14 |

## Changing bodies

Apply survival traits first. At 0 HP a borrowed body dies without death
saves. A melee knockout leaves it unconscious and stable with the soul
bound. It grants no claim. A critical killing blow ruins the body.

Only the killer may possess, bind or pass. The GM decides who directly
caused an indirect kill. Decide before the killer’s next turn ends or
when combat ends, whichever comes first. Death cancels unused claims.

Resolve possession and any eligible desperate retry immediately. Neither
takes an action, bonus action or reaction. Finish Multiattack first or
lose the remaining attacks on trying, even on failure. Enter where the
body fell. The abandoned body remains in place. Nobody can possess it
or bind a soul to it. Keep initiative. Gain no extra turn or refreshed
actions, bonus actions or reactions. Subtract distance already moved
from the new speed, minimum zero. A bound ally keeps their initiative
and acts on their next normal turn.

## Spending turns in Limbo

A thread connects a fallen soul to its companions. Violence pulls that
thread taut. When the fighting stops, familiar voices draw the soul back.

**During combat**, keep the soul in initiative. Set its d6 to 6 when its
body dies. Subtract 1 at the end of each of the soul’s own turns.

**When combat ends**, finish attacks and effects. Each surviving killer
must resolve or pass on every claim using the current dice. Expire any
unused claims before a reset. The GM decides when the danger has passed.
A brief retreat followed by renewed fighting is the same encounter.

- At 1–6, reset the die to 6. Pause the countdown until the next combat.
  The soul stays in Limbo. It can talk to allies by telepathy and help
  them plan. A recovery encounter is optional.
- At zero, remove the die. The soul must wait for a shrine. Ending combat
  cannot restore it.
- While in Limbo, use the Dexterity modifier of the body that died only
  to roll initiative for a new fight. Resume counting at the end of each
  turn you spend in Limbo. When you enter a new body, use its statistics
  and keep your place in the current turn order. **Linger is once per death.** A reset
  never restores a spent use.

For example, Ash ends a fight on 2. The GM calls the fight over. Ash resets
to 6 and helps the party compare clues during the journey. At the end of
her first turn in the next fight, she has 5 left if she spent no turns.

### Powers and binding

Powers take no action, bonus action or reaction. Pay 1 immediately before
each attack for Guide (ally advantage) or Haunt (enemy disadvantage).
Repeat while affordable, even in one turn. Advantage never stacks and
cancels disadvantage. No turns pass. Resolve the roll before checking zero.

Try Linger only above zero on your combat turn before the usual deduction.
Roll an unmodified d20. On 15 or higher, add 2 up to 6. Subtract 1 as
usual. Even a failed attempt spends Linger until your next death.

1. The killer can declare binding as soon as they make an eligible kill.
   They must choose before the end of their next turn. Name one ally still
   in Limbo. Binding and Reach require no action, bonus action or reaction.
2. Before the killer rolls, the fallen player can choose **Reach** if they
   have at least two turns left. Subtract 2 from their d6 immediately.
   For example, turn a 4 to a 2. Keep the same initiative order.
3. The killer rolls immediately. With Reach, roll two d20s and use the
   higher result. Otherwise roll one d20. This is one binding attempt.
4. Resolve the roll before checking for zero. If the die showed 2 and
   the soul spent both turns, success still brings the ally back. On
   failure at zero, the soul must wait for a shrine.

The optional Broken Shrine pauses the combat countdown inside its ring.
Leaving the ring resumes the count only during combat. Power costs always
apply immediately.

## Shrines and routine encounters

Souls at zero require a functioning shrine. Outside combat, souls with
time left can surrender it or wait for binding. Commit before any draw.
Calculate the lowest surviving PR minus 2 once, minimum 0. Step down the
CR ladder until the current deck has an eligible body. Each returning
soul draws independently at random at that CR. Use actual PR and full HP.
Agree before play what happens with no survivors.

Total only occupied bodies’ XP, even for equal CRs. Count combat-capable
CR 0 as 10 XP. At 70 XP or less use GM 2A’s CR 0 column. Otherwise use the
nearest four-body total on 2B, breaking ties down. If at least two bodies
have half maximum HP or less, use the next lower party CR row if available.
Cap routine enemies at occupied bodies. Drop guards first. For missing CRs
step down until eligible, reroll the formation or choose an alternative.

One survivor faces at most one routine enemy. For a lone CR 0 survivor,
skip the roll. Choose a CR 0 foe after comparing HP, AC, attack bonuses
and damage. Show an exit and a way to avoid combat. Consider negotiation,
a terrain challenge or recovery. Warn players before greater dangers.

## Generate from source

From the repository root, set up Python once on Linux or macOS.

```bash
python3 -m venv tools/.venv
source tools/.venv/bin/activate
python -m pip install -r tools/requirements.txt
```

With the environment active, rebuild and verify the complete set.

```bash
python game-aids/generate.py --check
```

Open `game-aids/build/Monster-Mash-Game-Aids-A5.pdf` or any individual PDF in
that folder. The command renders the [layouts](../tools/prototypes/)
with the bundled fonts, shared rank calculations and [scene tables](../tools/noncombat.json).
It works offline after setup. The original renderers also write PDFs and PNG
previews to `tools/build/`.

The check compares every face at 144 dpi with the reviewed references and checks
the individual cards, groups and combined deck against the PDFs in this folder.
For a design change, omit `--check` to preview the new layout. Both commands
write to ignored build folders and leave the reviewed PDFs alone.

## Licensing

Monster Mash game content is available under [CC BY 4.0](../LICENSE).
The software, including the generators, uses [GNU GPL v3](../tools/LICENSE).
See [attribution and reuse](../ATTRIBUTION.md) for credits and exceptions.

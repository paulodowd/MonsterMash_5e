# Encounter experiment · baseline

The public simulator uses 62 profiles with SRD 5.1 stat blocks and compares
against the files in [srd/](srd/Encounter-Results.md). The original 68-profile
aggregates in this directory document the GM card figures. Their full inputs
are private. Both studies use the same protocol.

From tools/ run `python simulate.py` for a small test or
`python simulate.py --full` to reproduce all 774 configurations. Both use
temporary copies and write to build/. Direct execution of run.py in arena/
overwrites the saved results. Use the wrapper instead.

The wrapper compiles battle.cpp with g++ and calls run.py and report.py in isolation. Defaults are 10,000 fights per cell, independent mt19937 seeds starting at 20261219 in run.py order. The same compiler and standard library are advisable for identical random draws. Jobs are deterministic within this environment. Do not treat the average over all jobs as an estimate: they include controls and alternative rules.

## Data

[profiles.txt](profiles.txt) contains the numbers used at runtime. The 62
creatures come directly from the [official SRD 5.1 PDF](https://media.dndbeyond.com/compendium-images/srd/5.1/SRD_CC_v5.1.pdf).
See [sources and attribution](../SOURCES.md). No download is needed to run
the simulator.

To verify or regenerate the profiles, save that PDF outside the checkout.
With the [tools environment](../README.md) active, run these commands from
`tools/`. The first compares every profile. The second writes a review copy.

```bash
python arena/extract.py --check "$HOME/Downloads/SRD_CC_v5.1.pdf"
mkdir -p build
python arena/extract.py "$HOME/Downloads/SRD_CC_v5.1.pdf" > build/profiles.txt
```

The extractor checks SHA-256
`2504d2a0abb0a4d491a939be4f17910a2dde0312570ab8d208080225ccf0a1f0`
before reading the PDF. Its column layout and attack choices are specific
to this edition. Compare changes with the [card index](../../monster-cards/index.csv)
before replacing the saved profiles. Run `python simulate.py --full` to
compare new results with the saved SRD study.

[pool](pool) lists one CR per line in ascending order from 0 to 7, including
1/8, 1/4 and 1/2. Order within a row affects seeded draws. The study selects
simple melee combatants and covers party CRs up to 5. It does not sample the
whole bestiary.

Each row contains the slug, CR index, AC, HP, Dexterity and Strength
modifiers, Pack Tactics flag, Parry bonus and attack count. Each attack
adds six integers for the attack bonus, dice count, die size, flat damage
modifier, extra die size and bludgeoning flag. The simulator uses the first
damage option for versatile weapons. Critical hits leave fixed damage
unchanged. The extractor specifies which melee attacks to repeat.

The Brown Bear uses **+5** for Bite and Claws as printed on SRD page 369.
The earlier comparison used +6. The corrected [SRD results](srd/Encounter-Results.md)
retain the original pool order, encounter definitions and seeds. The separate
[68-profile report](Encounter-Results.md) still records the historical study.

## Protocol
The original encounter card uses printed party XP and the closest four-body row, ties down. Ranks here index the CR ladder, with CR 0 = index 0. run.py implements the card percentages, rounding and +2 cap. CR 0 uses the special starter column. The GM veto, enemy redraw for missing CR and wounded adjustment are disabled in the main comparison. Each side draws independently with replacement, uniformly within each CR. Each formation gets equal trials. Apply d20 weights 3,4,3,3,4,3 out of 20 in Solo, Pair, Trio, Pack, Escort, Band order. Each party type is reported separately. Mixed parties are identified in cells.csv by their four CR labels. No averaging across party types is necessary.

Every body rolls d20 + Dex once. Random initiative ties, immediate death at zero, natural 1 miss, natural 20 double damage dice, zero damage floor. All in reach, no surprise, daylight penalties, spells, positioning, ranged tactics, resource carryover or healing except binding. No initiative reroll. Multiattacks switch target on a kill. Features include Pack Tactics and Martial Advantage with any surviving ally, boar Relentless, skeleton bludgeoning vulnerability, berserker Reckless, Parry when it converts a hit to a miss, and STR saves against prone for mastiff, wolf, dire wolf and worg. Prone grants attackers advantage until the target stands on its turn. Other traits including charges, leadership, bonus attacks, mobility, most control, defensive positioning and optional actions are omitted. This favours some bodies over others. No combatant chooses a different personal body mid-fight. No shrine travel or campaign loop.

## Output
cells.csv has one row per independent experiment. summary.csv contains d20-weighted means for six-formation jobs. All proportions are fractions of fights, including unbound. Divide unbound by win to condition on victory. Differences below about a percentage point in individual cells may be Monte Carlo noise. Model uncertainty is much larger.

- focus: both teams choose the lowest current absolute HP at turn start, ties random. No binding.
- scattered_foes: players focus, enemies select a random living player at turn start. both_random randomises both. Each attacker retargets after a kill.
- two_wounded: focus with the first two party slots at half HP rounded up. In mixed examples those are the two weakest CRs. wounded_easy_ applies the one-row reduction too, floored at CR 0.
- binding: focus, automatically spend each eligible instant kill on the active Limbo soul with least time remaining (ties by slot). Includes the final blow. An eligible kill is noncritical. Limbo lasts six subsequent personal turns. DC = clamp(7 + 2 × index difference, 2, 20), resurrect at half HP rounded up or full on 20; original initiative slot retained. scatter_bind uses random enemies. reach uses focus and automatically spends two Limbo turns for advantage whenever affordable, even on the last chance. Other Limbo powers and waiting to declare are omitted.
- mirror tests 4 vs 4. easier_ uses a lower row with healthy players. probe_ tests fixed groups. trial_ is a same-row trio under alternative tactics.
- win and loss reflect team elimination, cap 100 rounds. death means at least one player body lost, even if rescued. clean = victory without any such death. rounds includes the final partial round. window = any noncritical kill while an ally is in Limbo. rescue = at least one successful binding. unbound = party wins with at least one player still out at combat end, who could still be in Limbo. upgrade = a noncritical kill by a lower-rank player not spent on rescue (opportunity only). hp = mean of four individual remaining HP fractions with dead slots zero. This differs from total remaining HP divided by total initial HP.

# Sources and scope

The public monster cards and Giant Rat fixture are adapted from the
[SRD 5.1](https://media.dndbeyond.com/compendium-images/srd/5.1/SRD_CC_v5.1.pdf).
The cards add homebrew possession ranks. See the [deck index](../monster-cards/index.csv)
for source pages. The sample deck uses Brown Bear (369), Giant Rat (378),
Rat (387) and Wolf (393).

This work includes material taken from the System Reference Document 5.1 (“SRD 5.1”) by Wizards of the Coast LLC and available at https://dnd.wizards.com/resources/systems-reference-document. The SRD 5.1 is licensed under the Creative Commons Attribution 4.0 International License available at https://creativecommons.org/licenses/by/4.0/legalcode.

Bundled Lato and Playfair Display font files are unmodified. See each font folder
for the copyright notice and SIL Open Font License. Dependencies install separately.

Possession Rank, the Soul card, Limbo and the shrine rules are homebrew campaign material. They are independent of the bestiary data.

## GM set and encounter experiment

GM 2A/2B incorporate the previous encounter card. The 2014 Basic Rules supply
the CR/XP values. The formation budgets, possession rules, morale and encounter
choices are homebrew. The public simulator
[extracts](arena/extract.py) 62 numerical melee profiles directly from
SRD 5.1. It selects attacks, calculates ability modifiers and records the
modelled traits in [profiles.txt](arena/profiles.txt). See the [study notes](arena/README.md)
for the PDF checksum, selection method and verification commands.

The historical 68-profile experiment used numerical data from
[5ecompendium/bestiary](https://github.com/5ecompendium/bestiary) at revision
`cca658a7536f9e5afd795731bb70f96da700e76a`. The [MIT notice](third-party/bestiary-LICENSE.txt)
preserves the upstream credits for Saph and chisaipete. The historical
aggregate results remain available for comparison.

## Non-combat scenes

GM cards 4–6, noncombat.json and roll_scene.py are original campaign material.
The prompts and optional shrine effect are proposals for playtesting.

# Sons of the Forest weapon tiers

A compact weapon tier list for *Sons of the Forest*, plus the melee numbers behind it, kept as plain JSON so you can reuse them.

## Tier list

| Tier | Weapons |
|---|---|
| S | Katana, Rifle, Shotgun |
| A | Chainsaw, Modern Axe, Firefighter Axe, Crossbow, Compound Bow |
| B | Machete, Stun Baton, Revolver, Compact Pistol |
| C | Crafted Spear, Crafted Club, Utility Knife, Pickaxe, Tactical Axe, Stun Gun, Slingshot |
| D | Guitar, Putter |

## Why stamina matters for melee

Melee swings drain stamina, so damage per stamina matters more than raw damage:

| Weapon | Damage | Stamina / swing | Damage per stamina |
|---|---|---|---|
| Katana | 30 | 8 | 3.75 |
| Modern Axe | 30 | 9 | 3.33 |
| Firefighter Axe | 35 | 12 | 2.92 |

The Firefighter Axe hits hardest per swing, but the Katana gets the most out of each point of stamina and staggers mutants, which is why it tops the melee list. For ranged, the Rifle covers long range and the Shotgun covers close quarters.

## Use the data

```
python3 rank.py
```

Prints the melee weapons in `weapons.json` ordered by damage per stamina (Katana first).

## Full guide

Locations, stats, and base-building tips: https://sonsoftheforestguide.com/best-weapons-tier-list — more guides at https://sonsoftheforestguide.com/

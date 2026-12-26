GP2040-CE - MKXL Johnny Cage (Alle 3 Variationen P1 + Kombi A-D, 16,666 ms = 1 Frame)
=====================================================================================

WICHTIGE MKXL-STEUERUNG (im Vergleich zu MK11):
-----------------------------------------------
1. EX / Enhance (Meter Burn) = R2 (128), gleichzeitig mit der letzten Special-Taste gedrueckt.
2. Run-Input = F, F + R2 (erfordert Ausdauerleiste).
3. ACHTUNG X-Ray ("Here's Johnny!"): In MKXL ist Johnnys X-Ray (L2 + R2 = 192) ein KONTER
   (Counter/Parry), KEIN normaler Combo-Ender! Datei 08 & Slot 8 loesen ihn daher direkt als
   Instant-Counter aus (mit Hold-to-Repeat / auf gegnerischen Angriff timen).
4. Variations-Specials:
   - Universal    : Nut Punch (BD3 / EX BD3+R2), Shadow Kick (BF4 / EX BF4+R2), Flippy Kick (DB3 / EX DB3+R2), Forceball (BF2 / EX BF2+R2)
   - A-List       : Run Cancels (SKRC = BF4 Hold -> F,F+R2 | FBRC = BF2 Hold -> F,F+R2)
   - Fisticuffs   : Fist Bump (DD3 Chip-Buff), Speed Bag (B1,2,1,2,1,2)
   - Stunt Double : Mimic (DD1 / EX DD1+R2, 3 Klon-Ladungen), Mimic Rising Kick (DB3), Mimic Shadow Kick (BF4)

Inhalt (42 Dateien, 100% exaktes 16666-us Frame-Raster):
--------------------------------------------------------
- einzel_advanced/
    01 - 08  : Universal Midscreen-BnBs (F3,4 / 1,1,3 / B3,4 Low / F2,4 / NJP -> EX Nut Punch BD3+R2 -> Run -> 1,1,3 -> BF4 / DB3) & Instant Counter X-Ray
    09 - 12  : A-List (SKRC & FBRC) & Corner S4-Loops
    13 - 15  : Fisticuffs (Fist Bump DD3, Speed Bag B1,2,1,2,1,2) & Stunt Double (Mimic DD1 -> DB3 -> BD3)
    16 - 17d : 5 Brutalities (Eye Popping, Blood Spurt, Bring It On, Fall Guy, Flippy Kick)
    18a - 18f: 6 Instant Specials (EX BD3+R2, EX BF4+R2, EX DB3+R2, EX BF2+R2, DD3, EX DD1+R2)
    19a - 19d: Fatality 1 (Here's Johnny, Nah: B,F,B,F,1), Fatality 2 (Little Improv, Mittel: F,B,F,F), Stage Fatality (Nah: D,B,F,R2) & Klassic Fatality (Decapitation, Nah: F,F,D,U)
    20 - 23  : Die 4 staerksten kombinierten Super-Combos (Kombi A - D, P1)
- supercombos_p2/ -> P2-Versionen der 4 Super-Combos (Kombi A - D)
- JohnnyCage_MKXL_P1_8Slot_Kombi_MacroBlock.json
- JohnnyCage_MKXL_P1_8Slot_Standard_MacroBlock.json
- JohnnyCage_MKXL_P1_6Slot_MacroBlock.json

Feintuning-Tipps (MKXL Trainingsmodus):
---------------------------------------
- A-List SKRC / FBRC (09, 10, 12 & Kombi A): BF4 bzw. BF2 wird 8f (133328 us) gehalten und per
  F, F+R2 (8f) abgebrochen. Ausdauerleiste muss vor dem Start voll sein!
- EX Nut Punch (BD3+R2) -> Run -> 1,1,3: Standard-Wait nach EX Nut Punch ist 28f (466648 us).
  Bei leichtem Delay in 2-Frame-Schritten (+/-33332 us) nachjustieren.
- Stunt Double (15, Kombi C & D): Aktiviert DD1 (Mimic) direkt zu Beginn der Sequenz. Falls du
  Mimic bereits vorher im Neutral geladen hast, kannst du die ersten beiden Schritte weglassen.
- MKXL Einstellungen: Release Check (Negative Edge) AUS, Input Shortcuts AUS empfohlen.
  Hinweis: Exakte Brutality-Bedingungen im MKXL Move-List-Menue pruefen.

Import-Hinweis:
---------------
- Einzelne Combo: Inhalt einer JSON aus einzel_advanced/ kopieren und im GP2040-CE Web-Configurator
  (http://192.168.7.1) unter Add-Ons Configuration -> Input Macro -> [Slot] -> Advanced einfuegen.
- Backup-Block: In der exportierten .gp2040-Datei den bestehenden "macro"-Block ersetzen und mit
  aktiviertem "Add-Ons"-Haekchen wieder importieren.

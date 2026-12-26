GP2040-CE - MKXL Jax (Alle 3 Variationen P1 + Kombi A-D, 16,666 ms = 1 Frame)
=============================================================================

WICHTIGE MKXL-STEUERUNG (im Vergleich zu MK11):
-----------------------------------------------
1. EX / Enhance (Meter Burn) = R2 (128), gleichzeitig mit der letzten Special-Taste gedrueckt.
2. Run-Input = F, F + R2 (erfordert Ausdauerleiste).
3. X-Ray ("Sledge Hammer") = L2 + R2 (192, Online-Safe Doppel-Tap).
4. Variations-Specials:
   - Universal     : Dash Punch (BF2 / EX BF2+R2), Gotcha Grab (DB1 / EX DB1+R2 + 1 tappen), Ground Pound (DD4 / EX DD4+R2), Energy Wave (BF1)
   - Heavy Weapons : L.A.W. Rocket (BF1 / EX BF1+R2, per Hold 1 -> F,F+R2 Run-Cancelbar!), SMG (DB2 / EX DB2+R2)
   - Pumped Up     : Erweiterter Gotcha Beatdown (DB1+R2 bis 6-7 Treffer), EX Ground Shake (DD4+R2)
   - Wrestler      : Quad Grapple Chain Grab (DBF1 -> 2 -> 4 -> 3, EX DBF1+R2)

Inhalt (42 Dateien, 100% exaktes 16666-us Frame-Raster):
--------------------------------------------------------
- einzel_advanced/
    01 - 08  : Universal Midscreen-BnBs (F2,1,2,2+4 / 1,1 / B3,4 Low / B2 Overhead / 1,2,3 / NJP -> Dash Punch BF2 / Gotcha DB1) & X-Ray
    09 - 12  : Heavy Weapons (L.A.W. Run Cancel, EX SMG DB2+R2) & Universal Corner D1,2-Loops
    13 - 15  : Pumped Up (EX Gotcha Beatdown, EX Ground Shake) & Wrestler (Quad Grapple Corner)
    16 - 17d : 5 Brutalities (Gotcha Beatdown, Rocket Roll, Rag Doll, Ground Shake, Sledge Hammer)
    18a - 18f: 6 Instant Specials (EX BF2+R2, EX DB1+R2, EX DD4+R2, EX BF1+R2, EX DB2+R2, EX DBF1+R2)
    19a - 19d: Fatality 1 (T-Wrecks, Nah: F,B,D,2), Fatality 2 (Jax the Ribber, Nah: D,B,F,F), Stage Fatality (Nah: D,F,D,4) & Klassic Fatality (Arm Rip, Fern: D,F,D,F,1)
    20 - 23  : Die 4 staerksten kombinierten Super-Combos (Kombi A - D, P1)
- supercombos_p2/ -> P2-Versionen der 4 Super-Combos (Kombi A - D)
- Jax_MKXL_P1_8Slot_Kombi_MacroBlock.json
- Jax_MKXL_P1_8Slot_Standard_MacroBlock.json
- Jax_MKXL_P1_6Slot_MacroBlock.json

Feintuning-Tipps (MKXL Trainingsmodus):
---------------------------------------
- Heavy Weapons L.A.W. Run Cancel (09 & Kombi A): BF1 wird 8f (133328 us) gehalten und per F, F+R2
  (8f) abgebrochen. Ausdauerleiste muss vor dem Start voll sein!
- Quad Grapple Chain (15, 17b, 18f & Kombi C): DBF1 -> 2 (nach 34f) -> 4 (nach 30f) -> 3 (nach 30f).
  Falls ein Folgewurf zu frueh/spaet greift, die Pausen in 2-Frame-Schritten (+/-33332 us) anpassen.
- Corner D1,2-Loops: Standard-Wait nach D1,2 ist 14f (233324 us).
- MKXL Einstellungen: Release Check (Negative Edge) AUS, Input Shortcuts AUS empfohlen.
  Hinweis: Exakte Brutality-Bedingungen im MKXL Move-List-Menue pruefen.

Import-Hinweis:
---------------
- Einzelne Combo: Inhalt einer JSON aus einzel_advanced/ kopieren und im GP2040-CE Web-Configurator
  (http://192.168.7.1) unter Add-Ons Configuration -> Input Macro -> [Slot] -> Advanced einfuegen.
- Backup-Block: In der exportierten .gp2040-Datei den bestehenden "macro"-Block ersetzen und mit
  aktiviertem "Add-Ons"-Haekchen wieder importieren.

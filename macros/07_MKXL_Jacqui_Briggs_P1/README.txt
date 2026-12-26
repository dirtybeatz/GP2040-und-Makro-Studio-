GP2040-CE - MKXL Jacqui Briggs (Alle 3 Variationen P1 + Kombi A-D, 16,666 ms = 1 Frame)
=======================================================================================

WICHTIGE MKXL-STEUERUNG:
------------------------
1. EX / Enhance (Meter Burn) = R2 (128), gleichzeitig mit der letzten Special-Taste gedrueckt.
2. Run-Input = F, F + R2 (erfordert Ausdauerleiste).
3. X-Ray ("Chest Kavity") = L2 + R2 (192, Online-Safe Doppel-Tap).
4. Variations-Specials:
   - Universal : Bionic Dash (BF2 / EX Bionic Blast = BF2+R2)
   - Shotgun   : Shotgun Blast (DF2 / EX DF2+R2), Low Blast (DB2 / EX DB2+R2)
   - Full Auto : Hand Cannon (DF2 / EX DF2+R2), Up Rocket (DB2 / EX DB2+R2), Low Rocket (DF1 / EX DF1+R2)
   - High Tech : Quick Burst (DB4 / EX DB4+R2), Gauntlet Ignite (DD1)

Inhalt (42 Dateien, 100% exaktes 16666-us Frame-Raster):
--------------------------------------------------------
- einzel_advanced/
    01 - 08  : Universal Midscreen-BnBs (1,2,1,2 / 4,U4 / F1,2 / B3,3 / B1,4 / 3,3 / NJP -> Bionic Dash BF2) & X-Ray
    09 - 12  : Shotgun Variation (EX Low Blast DB2+R2, EX Shotgun DF2+R2 & Corner 4,U4-Loops)
    13 - 15b : Full Auto (Hand Cannon DF2, Up Rocket DB2 Corner) & High Tech (Gauntlet Ignite DD1, Quick Burst DB4)
    16 - 17d : 5 Brutalities (Mind Blown, Heavy Weapons, Shrapnel, Overload, Gun Show)
    18a - 18f: 6 Instant Specials (EX BF2+R2, EX DF2+R2, EX DB2+R2, EX DF1+R2, EX DB4+R2, DD1)
    19a - 19c: Fatality 1 (Blown Out, Nah: B,F,B,F,2), Fatality 2 (Fist Pump, Nah: F,D,B,4) & Stage Fatality (Nah: D,F,D,4)
    20 - 23  : Die 4 staerksten kombinierten Super-Combos (Kombi A - D, P1)
- supercombos_p2/ -> P2-Versionen der 4 Super-Combos (Kombi A - D)
- JacquiBriggs_MKXL_P1_8Slot_Kombi_MacroBlock.json
- JacquiBriggs_MKXL_P1_8Slot_Standard_MacroBlock.json
- JacquiBriggs_MKXL_P1_6Slot_MacroBlock.json

Feintuning-Tipps (MKXL Trainingsmodus):
---------------------------------------
- 4,U4 -> Run -> 1,2,1,2: Standard-Wait nach 4,U4 ist 299988 us (18f) + 8f Run (133328 us).
  Bei leichtem Online-Delay in 2-Frame-Schritten (+/-33332 us) nachjustieren.
- Shotgun EX Low Blast (DB2+R2) / EX Shotgun (DF2+R2) -> 4,U4: Wait liegt bei 24f - 26f.
- MKXL Einstellungen: Release Check (Negative Edge) AUS, Input Shortcuts AUS empfohlen.
  Hinweis: Exakte Brutality-Bedingungen im MKXL Move-List-Menue beachten (z. B. volle Ladung in High Tech).

Import-Hinweis:
---------------
- Einzelne Combo: Inhalt einer JSON aus einzel_advanced/ kopieren und im GP2040-CE Web-Configurator
  (http://192.168.7.1) unter Add-Ons Configuration -> Input Macro -> [Slot] -> Advanced einfuegen.
- Backup-Block: In der exportierten .gp2040-Datei den bestehenden "macro"-Block ersetzen und mit
  aktiviertem "Add-Ons"-Haekchen wieder importieren.

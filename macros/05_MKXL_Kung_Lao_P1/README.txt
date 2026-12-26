GP2040-CE - MKXL Kung Lao (Alle 3 Variationen P1 + Kombi A-D, 16,666 ms = 1 Frame)
==================================================================================

WICHTIGE MKXL-STEUERUNG (im Vergleich zu MK11):
-----------------------------------------------
1. EX / Enhance (Meter Burn) liegt in MKXL auf R2 (Block = 128) und wird GLEICHZEITIG
   mit der letzten Special-Taste gedrueckt (z. B. EX Cyclone / Vortex = D, F, 1+R2),
   NICHT danach auf R1!
2. Run-Input in MKXL = F, F + R2 (Ausdauerleiste erforderlich).
3. X-Ray ("Head Trauma") = L2 + R2 (192, Online-Safe Doppel-Tap).
4. Dive Kick = (Air) D + 4 (EX Multi Kick = (Air) D + 4 + R2) — laesst sich nach Spin
   (DF1) direkt als J3 ~ D4 eingeben und anschließend am Boden mit B3,2,1 / 2,1 / B1,2
   fortsetzen!
5. Automatischer Seitenwechsel nach Teleport (DU -> 2 in Datei 07):
   Da Kung Lao beim Teleport hinter dem Gegner landet, spiegelt Datei 07 alle
   nachfolgenden physischen Links/Rechts-Richtungen (262144 <-> 524288) automatisch.

Inhalt (42 Dateien, 100% exaktes 16666-us Frame-Raster):
--------------------------------------------------------
- einzel_advanced/
    01 - 08  : Universal Midscreen-BnBs (B3,2,1 / F2,3 / 1,1,2,1,2 / B1,2 / 4,4 Run / B2 Overhead / DU -> 2 Teleport -> Spin DF1 -> J3 ~ D4 -> Hat BF2 / B1,2,2+4 & X-Ray L2+R2)
    09 - 12  : Tempest Variation (Tornado DF1, EX Cyclone DF1+R2, EX Orbiting Hat DB1+R2 & Hat Spin DB1 Pressure)
    13 - 15  : Buzz Saw (0-Bar Hat Grinder BF2, 1-Bar EX Buzz Saw BF2+R2) & Hat Trick (0-Bar Hat Trap DF2 -> Call Back DD2)
    16 - 17d : Alle 5 offiziellen MKXL Brutalities (Spin Cycle, Grind Away, Z Hat, Klassic Toss, Open Wide [inkl. 15x Square Auto-Tap!])
    18a - 18f: 6 Instant Specials (EX Vortex/Cyclone DF1+R2, EX Hat/Buzz Saw/Hat-A-Rang BF2+R2, EX Orbiting Hat DB1+R2, EX Low Buzz Saw/Away Trap DB2+R2, EX Upward Buzz Saw/Hat Trap DF2+R2, Teleport Throw DU -> 3)
    19a - 19d: Fatality 1 (Face Grind, Nah: D,B,D,F,4), Fatality 2 (Flower Pot, Nah: D,F,D,B,1), Stage Fatality (Nah: D,F,D,3) & Klassic Fatality (Hat Split, Nah: F,B,F,3)
    20 - 23  : Die 4 staerksten kombinierten Super-Combos (Kombi A - D, P1)
- supercombos_p2/ -> P2-Versionen der 4 Super-Combos (Kombi A - D)
- KungLao_MKXL_P1_8Slot_Kombi_MacroBlock.json    -> 8-Slot Backup-Block inkl. Kombi A, B, C & D
- KungLao_MKXL_P1_8Slot_Standard_MacroBlock.json -> Klassischer 8-Slot Backup-Block (Universal + Tempest + Buzz Saw + Hat Trick)
- KungLao_MKXL_P1_6Slot_MacroBlock.json          -> Kompakter 6-Slot Backup-Block (alle 3 Variationen)

Trigger-Belegung im 8-Slot Kombi-Block (useMacroTriggerButton: 1, macroType: 3 Hold to Repeat):
-----------------------------------------------------------------------------------------------
  Slot 1: Macro + B3 (4)   -> XL KL B321 0B    (Universal 0-Bar: B3,2,1 -> DF1 -> J3 ~ D4 -> B3,2,1 -> BF2)
  Slot 2: Macro + B4 (8)   -> XL KL Tmp 1B     (Tempest 1-Bar ~35%: B3,2,1 -> EX DF1 -> NJP -> J3 ~ D4 -> B3,2 -> BF2)
  Slot 3: Macro + R1 (32)  -> XL KL Buzz 0B    (Buzz Saw 0-Bar ~30%: 1,1,2,1,2 -> DF1 -> Run -> 4 -> BF2 -> J3 ~ D4 -> B1,2,2+4)
  Slot 4: Macro + L1 (16)  -> XL KombiA Crn0B  (Universal Corner 0-Bar ~41%: 4,4 -> B3,2,1 -> DF1 -> J2 -> JB3 ~ D4 -> F+L1)
  Slot 5: Macro + B1 (1)   -> XL KombiB 2Spin  (Tempest 1-Bar Doppel-Spin: B3,2,1 -> DF1 -> J3 ~ D4 -> B3,2,1 -> EX DF1 -> NJP -> Run -> B3,2 -> BF2)
  Slot 6: Macro + B2 (2)   -> XL KombiC Buzz2B (Buzz Saw 2-Bar: B3,2,1 -> EX BF2 -> Run -> B3,2 -> DF1 -> J3 ~ D4 -> B1,2 -> EX DB2)
  Slot 7: Macro + R2 (128) -> XL KombiD TmpXR  (Tempest X-Ray: B3,2,1 -> EX DF1 -> NJP -> Run -> 4,4 -> B3,2 -> X-Ray)
  Slot 8: Macro + L2 (64)  -> XL KL UniXR      (Universal X-Ray: F2,3 -> DF1 -> NJP -> 4 -> X-Ray)

Trigger-Belegung im 6-Slot Block (Macro + Taste):
-------------------------------------------------
  Slot 1: B3 (4)   -> XL KL B321 0B
  Slot 2: B4 (8)   -> XL KL 11212 Pun
  Slot 3: R1 (32)  -> XL KL Tmp 1B
  Slot 4: B1 (1)   -> XL KL Buzz 0B
  Slot 5: B2 (2)   -> XL KL HatTrk 0B
  Slot 6: R2 (128) -> XL KL UniXR

Feintuning-Tipps (MKXL Trainingsmodus):
---------------------------------------
- Spin (DF1) -> J3 ~ Dive Kick (D4): Standard-Wait nach Spin ist 533312 us (32f), nach
  EX Cyclone 566644 us (34f). Falls J3 zu tief oder zu hoch trifft, in 2-Frame-Schritten
  (+/-33332 us) anpassen.
- Dive Kick (D4) -> Boden-Follow-up (B3,2,1 / 2,1 / B1,2): Standard-Wait ist 333320 us (20f).
  Falls der Starter noch in der Landung verschluckt wird, auf 22f (366652 us) erhoehen.
- Hat Trick Call Back (Datei 15): 4 ~ DF2 platziert die Falle hinter dem Gegner, B1,2 ~ DD2
  zieht sie direkt durch den Gegner zurueck. Bei leichtem Delay den Wait nach DF2 (233324 us
  = 14f) um +/-2 Frames anpassen.
- MKXL Einstellungen: Release Check (Negative Edge) AUS, Input Shortcuts AUS empfohlen.

Brutality-Bedingungen (MKXL):
-----------------------------
  16  Spin Cycle   (Tempest)   : >50% HP uebrig, letzter Treffer = Cyclone (DF1+R2)
  17a Grind Away   (Buzz Saw)  : Sprungdistanz, letzter Treffer = Upward Buzz Saw (DF2+R2)
  17b Z Hat        (Hat Trick) : Hat Trap (DF2) oder Away Hat Trap (DB2) aktiv, letzter Treffer = Call Back (DD2 / DD2+R2)
  17c Klassic Toss (Alle)      : Sprungdistanz, letzter Treffer = Hat Toss (BF2) + Down/Up halten (Buzz Saw: 2 halten)
  17d Open Wide    (Alle)      : Letzter Treffer = Throw (L1), waehrend des Wurfs 15x 1 oder 2 druecken (im Makro automatisiert!)

Import-Hinweis:
---------------
- Einzelne Combo: Inhalt einer Datei aus einzel_advanced/ kopieren und im GP2040-CE Web-Configurator
  (http://192.168.7.1) unter Add-Ons Configuration -> Input Macro -> [Slot] -> Advanced einfuegen.
- Backup-Block: In der exportierten .gp2040-Datei den bestehenden "macro"-Block ersetzen und mit
  aktiviertem "Add-Ons"-Haekchen wieder importieren.

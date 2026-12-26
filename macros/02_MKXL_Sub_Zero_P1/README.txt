GP2040-CE - MKXL Sub-Zero (Alle 3 Variationen P1 + Kombi A-D, 16,666 ms = 1 Frame)
==================================================================================

WICHTIGE UNTERSCHIEDE ZU MK11:
------------------------------
1. Ice Ball liegt in MKXL auf DF2 (Dreieck), NICHT DF1! (EX Ice Blast = DF2+R2)
2. Slide liegt in MKXL auf BF4 (Kreis), NICHT BF3! (EX Icy Slide = BF4+R2)
3. EX / Enhance (Meter Burn) liegt auf R2 (Block = 128) und wird GLEICHZEITIG mit
   der letzten Special-Taste gedrueckt (z. B. EX Frost Bomb = D, B, 1+R2), NICHT R1!
4. Run-Input in MKXL = F, F + R2 (Ausdauerleiste erforderlich).
5. X-Ray ("Deep Freeze") = L2 + R2 (192, Doppel-Tap).
6. Automatischer Seitenwechsel in Unbreakable (Datei 15):
   Bei aktiver Frozen Aura (DB3) friert EX Icy Slide (BF4+R2) den Gegner nach dem
   Seitenwechsel ein. Das Makro spiegelt alle nachfolgenden Richtungen (262144 <-> 524288)
   automatisch, sodass J2, B2, Run und F4,2 ~ BF4 sauber in die neue Richtung laufen.

Inhalt (42 Dateien, 100% exaktes 16666-us Frame-Raster):
--------------------------------------------------------
- einzel_advanced/
    01 - 08  : Universal Midscreen-BnBs (B1,2 / 1,1 / B2 Overhead / F4,2 / B3,3 Low EX Frost Bomb / NJP -> Ice Ball DF2 -> Slide BF4 [EX] & X-Ray L2+R2)
    09 - 12  : Grandmaster Corner & Ice Klone Loops (B2-Loops, D1-Juggles, B1,2 ~ DB2 Klone, EX Frost Bomb DB1+R2 & Klone Toss DF1)
    13 - 15  : Cryomancer (0-Bar F4,2,1+3 Restand, 1-Bar EX Crushing Hammer DB2+R2) & Unbreakable (DB3 Aura + EX Icy Slide Freeze Combo)
    16 - 17d : Alle 5 offiziellen MKXL Brutalities (Frozen Dinner, Snow Ball, Pick Your Brain, Ice Cubed, Splitting Image)
    18a - 18f: 6 Instant Specials (EX Ice Blast DF2+R2, EX Icy Slide BF4+R2, EX Frost Bomb DB1+R2, EX DB2+R2 Hammer/Ice Statue/Barrier, EX Polar Puncture DBF3+R2, EX Ice Aura DB3+R2)
    19a - 19d: Fatality 1 (Chest Kold, Nah: B,F,D,B,4), Fatality 2 (Bed of Ice, Nah: D,B,D,F,4), Stage Fatality (Nah: F,D,B,2) & Klassic Fatality (Head Rip, Nah: F,D,F,2)
    20 - 23  : Die 4 staerksten kombinierten Super-Combos (Kombi A - D, P1)
- supercombos_p2/ -> P2-Versionen der 4 Super-Combos (Kombi A - D)
- SubZero_MKXL_P1_8Slot_Kombi_MacroBlock.json    -> 8-Slot Backup-Block inkl. Kombi A, B, C & D
- SubZero_MKXL_P1_8Slot_Standard_MacroBlock.json -> Klassischer 8-Slot Backup-Block (Universal + GM + Cryo + Unbreakable)
- SubZero_MKXL_P1_6Slot_MacroBlock.json          -> Kompakter 6-Slot Backup-Block (alle 3 Variationen)

Trigger-Belegung im 8-Slot Kombi-Block (useMacroTriggerButton: 1, macroType: 3 Hold to Repeat):
-----------------------------------------------------------------------------------------------
  Slot 1: Macro + B3 (4)   -> XL SubZ B12 0B   (Universal 0-Bar: B1,2 -> DF2 -> J1 -> 2,4,2 -> Run -> 1 -> F4,2 -> BF4)
  Slot 2: Macro + B4 (8)   -> XL SubZ GM Crnr  (Grandmaster Corner 0-Bar: B2 -> B2 -> D1 -> D1 -> B1,2 -> DB2 -> NJP -> J2 -> F1,2)
  Slot 3: Macro + R1 (32)  -> XL SubZ Cryo 0B  (Cryomancer 0-Bar ~32%: B1,2 -> DF2 -> J1 -> B2 -> Run -> F4,2,1+3 Restand)
  Slot 4: Macro + L1 (16)  -> XL KombiA Cryo1B (Cryomancer 1-Bar ~39%: B1,2 -> EX DB2 -> B2 -> Run -> F4,2,1+3)
  Slot 5: Macro + B1 (1)   -> XL KombiB Cryo2B (Cryomancer 2-Bar: F4,2 -> EX DBF3 -> B1,2 -> EX DB2 -> B2 -> Run -> F4,2,1+3)
  Slot 6: Macro + B2 (2)   -> XL KombiC GM 1B  (Grandmaster Corner 1-Bar: B2 -> B2 -> D1 -> B1,2 -> DB2 -> NJP -> J2 -> B1,2 -> EX DB1 -> B1,2 -> BF4)
  Slot 7: Macro + R2 (128) -> XL KombiD CrnXR  (Cryomancer Corner X-Ray: B1,2 -> DF2 -> J1 -> B2 -> B2 -> F1,2 -> X-Ray)
  Slot 8: Macro + L2 (64)  -> XL SubZ UniXR    (Universal X-Ray: 1,1 -> DF2 -> J1 -> B1,2 -> X-Ray)

Trigger-Belegung im 6-Slot Block (Macro + Taste):
-------------------------------------------------
  Slot 1: B3 (4)   -> XL SubZ B12 0B
  Slot 2: B4 (8)   -> XL SubZ OH B2
  Slot 3: R1 (32)  -> XL SubZ GM Crnr
  Slot 4: B1 (1)   -> XL SubZ Cryo 0B
  Slot 5: B2 (2)   -> XL SubZ Unb Aura
  Slot 6: R2 (128) -> XL SubZ UniXR

Feintuning-Tipps (MKXL Trainingsmodus):
---------------------------------------
- Grandmaster Corner B2 -> B2 -> D1 -> B1,2 ~ DB2: Der D1-Juggle haelt den Gegner genau auf
  Hoehe fuer B1,2 ~ Klone. Falls der Klone den Gegner knapp verfehlt, passe den Wait bei D1
  (166660 us = 10f) in 2-Frame-Schritten (+/-33332 us) an.
- B2 -> Run -> F4,2: Standard-Wait nach B2 ist 299988 us (18f), danach 8f Run (133328 us).
  Je nach Entfernung die Run-Dauer um +/-2 Frames (+/-33332 us) feinjustieren.
- Cryomancer Polar Puncture (DBF3): Nutzt die MKXL-Patch-Version (Command Grab). Release Check
  (Negative Edge) unbedingt AUS schalten, damit B1,2 ~ DBF3 nicht als Frost Hammer (DB2) ausloest.
- Unbreakable Frozen Aura: Liegt in MKXL (aktueller Patch) auf DB3 (EX = DB3+R2), waehrend
  Ice Burst weiterhin auf DB1 liegt.

Brutality-Bedingungen (MKXL):
-----------------------------
  16  Frozen Dinner   (Alle)        : Gegner mit DF2 einfrieren, letzter Treffer = D2
  17a Snow Ball       (Alle)        : Fullscreen, Gegner eingefroren, letzter Treffer = DF2+R2
  17b Pick Your Brain (Cryomancer)  : 6+-Hit-Kombo, letzter Treffer = Polar Puncture (DBF3)
  17c Ice Cubed       (Unbreakable) : Frozen Aura (DB3) aktiv, letzter Treffer = EX Icy Slide (BF4+R2)
  17d Splitting Image (Grandmaster) : Ice Klone (DB2) mit Ice Burst (DB1) sprengen + Back halten

Import-Hinweis:
---------------
- Einzelne Combo: Inhalt einer Datei aus einzel_advanced/ kopieren und im GP2040-CE Web-Configurator
  (http://192.168.7.1) unter Add-Ons Configuration -> Input Macro -> [Slot] -> Advanced einfuegen.
- Backup-Block: In der exportierten .gp2040-Datei den bestehenden "macro"-Block ersetzen und mit
  aktiviertem "Add-Ons"-Haekchen wieder importieren.

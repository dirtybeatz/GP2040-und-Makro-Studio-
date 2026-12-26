GP2040-CE - MKXL Liu Kang (Alle 3 Variationen P1 + Kombi A-D, 16,666 ms = 1 Frame)
==================================================================================

WICHTIGE UNTERSCHIEDE ZU MK11:
------------------------------
1. Flying Dragon Kick liegt in MKXL auf BF2 (Dreieck), NICHT BF3!
   Low Fireball liegt auf BF3 (Kreuz), High Fireball auf BF1 (Viereck), Dragon's Roar auf DB2.
2. Bicycle Kick (Dragon's Fire / Dualist) & Windmill Punch (Flame Fist) liegen auf FBF4
   (Vor, Zurueck, Vor + Kreis), NICHT BF4!
3. EX / Enhance (Meter Burn) liegt auf R2 (Block = 128) und wird bei den meisten Specials
   GLEICHZEITIG mit der letzten Taste gedrueckt (z. B. EX Dragon's Wrath = D, B, 2+R2), NICHT R1!
   Ausnahme Dragon's Fire Bicycle Kick Flip-Kick-Launcher: FBF4 eingeben und waehrend der Kicks
   R2 druecken (in den Makros als Online-Safe Doppel-Tap nach 18f hinterlegt).
4. Run-Input in MKXL = F, F + R2 (Ausdauerleiste erforderlich).
5. Fireball Run Cancel (FBRC, Dragon's Fire): BF1 halten (8f) -> F, F + R2 (kostet Ausdauer).
6. X-Ray ("For The Shaolin") = L2 + R2 (192, Doppel-Tap).

Inhalt (42 Dateien, 100% exaktes 16666-us Frame-Raster):
--------------------------------------------------------
- einzel_advanced/
    01 - 08  : Universal & Dragon's Fire Midscreen-BnBs (1,1,3 / F2,1,3 / NJP / F4,4 -> Bicycle Kick FBF4 [MB Flip Kick] -> Flying Kick BF2 / D2 & X-Ray L2+R2)
    09 - 12  : Dragon's Fire FBRC (BF1 Hold -> Run Cancel) & Corner Loops (iAFB x3 0-Bar & 1-Bar, Easy 0-Bar B3,4 Corner BnB)
    13 - 15b : Flame Fist (Windmill Punch FBF4, Shaolin Flame DD1 + EX Windmill) & Dualist (1,1 ~ DD1 Stance-Cancel BnB, F2,1,3 -> FBF4 -> BF2)
    16 - 17d : Alle 5 offiziellen MKXL Brutalities (Dragon's Den, Tread Lightly, Kounter Top, Hot Mess, Hot Head)
    18a - 18f: 6 Instant Specials (EX Flying Dragon Strike BF2+R2, EX Dragon's Wrath DB2+R2, EX Fireball BF1+R2, EX Bicycle/Windmill Flurry FBF4+R2, EX Dragon Parry DB3+R2, Low Fireball BF3)
    19a - 19c: Fatality 1 (Sore Throat, Nah: D,D,B,F,F), Fatality 2 (Splitter, Nah: B,F,D,U) & Stage Fatality (Nah: D,F,B,3)
    20 - 23  : Die 4 staerksten kombinierten Super-Combos (Kombi A - D, P1)
- supercombos_p2/ -> P2-Versionen der 4 Super-Combos (Kombi A - D)
- LiuKang_MKXL_P1_8Slot_Kombi_MacroBlock.json    -> 8-Slot Backup-Block inkl. Kombi A, B, C & D
- LiuKang_MKXL_P1_8Slot_Standard_MacroBlock.json -> Klassischer 8-Slot Backup-Block (Universal + DF + FF + Dualist)
- LiuKang_MKXL_P1_6Slot_MacroBlock.json          -> Kompakter 6-Slot Backup-Block (alle 3 Variationen)

Trigger-Belegung im 8-Slot Kombi-Block (useMacroTriggerButton: 1, macroType: 3 Hold to Repeat):
-----------------------------------------------------------------------------------------------
  Slot 1: Macro + B3 (4)   -> XL LK 113 0B     (Universal 0-Bar: 1,1,3 -> B3,4 -> F4,4 -> BF2)
  Slot 2: Macro + B4 (8)   -> XL LK DF 1B      (Dragon's Fire 1-Bar: F4,4 -> FBF4, R2 -> NJP -> B3,3 -> FBF4 -> D2)
  Slot 3: Macro + R1 (32)  -> XL LK FF 0B      (Flame Fist 0-Bar: 1,1,3 -> B3,4 -> F4,4 -> FBF4 Windmill Punch)
  Slot 4: Macro + L1 (16)  -> XL KombiA FBRC   (DF 1-Bar FBRC: F4,4 -> FBRC -> F4,4 -> FBF4, R2 -> NJP -> Run -> B3,4 -> F2,1,3 -> FBF4 -> D2)
  Slot 5: Macro + B1 (1)   -> XL KombiB iAFBx4 (DF Corner 1-Bar ~48%: F4,4 -> FBF4, R2 -> iAFB x4 -> F2,1,3 -> FBF4 -> 1,1 -> BF2)
  Slot 6: Macro + B2 (2)   -> XL KombiC FFCrn  (Flame Fist Corner 1-Bar: DD1 -> 1,1,3 -> B3,4 -> F2,1,3 -> EX FBF4 -> D2)
  Slot 7: Macro + R2 (128) -> XL KombiD DFXR   (DF X-Ray: F4,4 -> FBF4, R2 -> NJP -> Run -> B3,4 -> F4,4 -> X-Ray)
  Slot 8: Macro + L2 (64)  -> XL LK UniXR      (Universal X-Ray: 1,1,3 -> B3,4 -> F4,4 -> X-Ray)

Trigger-Belegung im 6-Slot Block (Macro + Taste):
-------------------------------------------------
  Slot 1: B3 (4)   -> XL LK 113 0B
  Slot 2: B4 (8)   -> XL LK DF 1B
  Slot 3: R1 (32)  -> XL LK DF Crn0B
  Slot 4: B1 (1)   -> XL LK FF 0B
  Slot 5: B2 (2)   -> XL LK Dual 0B
  Slot 6: R2 (128) -> XL LK UniXR

Feintuning-Tipps (MKXL Trainingsmodus):
---------------------------------------
- Dragon's Fire Bicycle Kick MB (FBF4, R2): Standard-Delay bis zum R2-Doppel-Tap ist 299988 us
  (18f), danach 433316 us (26f) bis NJP bzw. 399984 us (24f) im Corner. Falls der Flip-Kick-Stomp
  zu frueh oder zu spaet abhebt, in 2-Frame-Schritten (+/-33332 us) nachjustieren.
- Corner iAFB-Loops (Dateien 10, 11 & Kombi B): Instant Air Fireball nutzt UF -> B -> F+1 mit
  199992 us (12f) Landepause dazwischen. Je nach Charakter-Hitbox die Pause um +/-2 Frames anpassen.
- Fireball Run Cancel (Dateien 09 & Kombi A): BF1 wird 8f (133328 us) gehalten und per F, F+R2
  (8f) abgebrochen. Ausdauerleiste muss vor dem Start voll sein!
- Fatalities 1 & 2: Beide sind reine Richtungseingaben ohne finale Schlagtaste (nah am Gegner).
- MKXL Einstellungen: Release Check (Negative Edge) AUS, Input Shortcuts AUS empfohlen (damit
  F4,4 ~ FBF4 und 1,1 ~ DD1 sauber ausloesen).

Brutality-Bedingungen (MKXL):
-----------------------------
  16  Dragon's Den  (Alle)          : 3x Dragon's Roar (DB2) im Match treffen, letzter Treffer = EX DB2+R2
  17a Tread Lightly (Dragon's Fire) : Letzter Treffer = Enhanced Bicycle Kick (FBF4, R2) oder Bicycle Flurry
  17b Kounter Top   (Flame Fist)    : Down halten beim letzten Treffer mit EX Dragon Parry (DB3+R2)
  17c Hot Mess      (Dualist)       : 5x Solar Flare (BF1) im Match ausfuehren, letzter Treffer = EX BF1+R2
  17d Hot Head      (Alle)          : Letzter Treffer = Air Fireball ((Air) BF1) direkt auf den Kopf
  18f Deep Fried    (Secret, Alle)  : Fullscreen-Distanz, stehender Gegner, letzter Treffer = Low Fireball (BF3)

Import-Hinweis:
---------------
- Einzelne Combo: Inhalt einer Datei aus einzel_advanced/ kopieren und im GP2040-CE Web-Configurator
  (http://192.168.7.1) unter Add-Ons Configuration -> Input Macro -> [Slot] -> Advanced einfuegen.
- Backup-Block: In der exportierten .gp2040-Datei den bestehenden "macro"-Block ersetzen und mit
  aktiviertem "Add-Ons"-Haekchen wieder importieren.

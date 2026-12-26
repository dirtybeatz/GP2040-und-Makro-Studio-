GP2040-CE - MKXL Scorpion (Alle 3 Variationen P1 + Kombi A-D, 16,666 ms = 1 Frame)
==================================================================================

WICHTIGE UNTERSCHIEDE ZU MK11:
------------------------------
1. EX / Enhance (Meter Burn) liegt in MKXL auf R2 (Block = 128) und wird GLEICHZEITIG
   mit der letzten Special-Taste gedrueckt (z. B. EX Teleport = D, B, 3+R2), NICHT R1!
2. Run-Input in MKXL = F, F + R2 (Ausdauerleiste erforderlich).
3. X-Ray = L2 + R2 (192, Doppel-Tap).
4. Automatischer Seitenwechsel nach Teleport (DB3 / EX DB3):
   Da Scorpions Teleport in MKXL hinter den Gegner wechselt, spiegeln alle Makros in
   diesem Paket die physischen Links/Rechts-Richtungen (262144 <-> 524288) automatisch
   nach jedem DB3! Die P2-Versionen in supercombos_p2/ sind entsprechend komplett
   fuer die rechte Startseite gespiegelt.

Inhalt (42 Dateien, 100% exaktes 16666-us Frame-Raster):
--------------------------------------------------------
- einzel_advanced/
    01 - 08  : Universal Midscreen-BnBs (2,1,4 / 1,1,4 / 1,2,3 / B3 Low / F4 Overhead / B1,2 -> Teleport DB3 -> Spear BF1 -> Takedown BF4 / X-Ray L2+R2)
    09 - 12  : Ninjutsu & NJP-Routen (B2/F2 Schwert-Loops, Triple-B2, 2,1,2 Hard Knockdown & Inferno 0-Bar NJP 40% Optimal)
    13 - 15  : Hellfire (Flame Aura DB4, Fireball Run Cancel DB1 -> F,F+R2) & Inferno (Minion Grab DB4) BnBs
    16 - 17d : Alle 5 offiziellen MKXL Brutalities (Get Over Here, Shirai Ryu Fire, Just A Scratch, Nether Hole, Little Devil)
    18a - 18f: 6 Instant Specials (EX Flameport DB3+R2, EX Double Spear BF1+R2, EX Takedown BF4+R2, DB4 Aura/Minion Grab, EX DB1 Fire Ball/Minion Slam, DB2 Demon Fire/Minion Drop)
    19a - 19d: Fatality 1 (Stop Ahead, Mittel: D,B,F,2), Fatality 2 (Who's Next!, Mittel: D,B,F,U), Stage Fatality (Nah: D,D,1) & Klassic Fatality (Toasty!, Mittel: R2 halten + U,U, 2)
    20 - 23  : Die 4 staerksten kombinierten Super-Combos (Kombi A - D, P1)
- supercombos_p2/ -> P2-Versionen der 4 Super-Combos (Kombi A - D)
- Scorpion_MKXL_P1_8Slot_Kombi_MacroBlock.json    -> 8-Slot Backup-Block inkl. Kombi A, B, C & D
- Scorpion_MKXL_P1_8Slot_Standard_MacroBlock.json -> Klassischer 8-Slot Backup-Block (Universal + Ninjutsu + Hellfire)
- Scorpion_MKXL_P1_6Slot_MacroBlock.json          -> Kompakter 6-Slot Backup-Block (alle 3 Variationen)

Trigger-Belegung im 8-Slot Kombi-Block (useMacroTriggerButton: 1, macroType: 3 Hold to Repeat):
-----------------------------------------------------------------------------------------------
  Slot 1: Macro + B3 (4)   -> XL Scorp 214 0B  (Universal 0-Bar: 2,1,4 -> DB3 -> 2,1 -> BF1 -> J2 -> F4 -> DB3)
  Slot 2: Macro + B4 (8)   -> XL Scorp Ninj 0B (Ninjutsu 0-Bar: 2,1,4 -> DB3 -> B2 -> 2,1 -> BF1 -> J2 -> 2,1,2 HKD)
  Slot 3: Macro + R1 (32)  -> XL Scorp Inf 0B  (Inferno 0-Bar: 2,1,4 -> DB3 -> 2,1 -> DB4 -> J2 -> 4 -> BF1 -> J2 -> 4 -> DB3)
  Slot 4: Macro + L1 (16)  -> XL KombiA Ninj1B (Ninjutsu 1-Bar ~40%: 2,1,4 -> DB3 -> B2 -> 2,1,4 -> EX DB3 -> Run -> 2,1 -> BF1 -> J2 -> 2,1,2)
  Slot 5: Macro + B1 (1)   -> XL KombiB HF 1B  (Hellfire 1-Bar: F4 -> DB4 -> 2,1,4 -> DB3 -> 2,1 -> BF1 -> J2 -> 2,1,4 -> EX DB3 -> J4 -> Air DB3)
  Slot 6: Macro + B2 (2)   -> XL KombiC Inf 1B (Inferno 1-Bar ~39%: 1,2,3 -> DB3 -> 4 -> DB4 -> J2 -> 2,1,4 -> EX DB3 -> Run -> 2,1 -> BF1 -> J2 -> 4 -> DB3)
  Slot 7: Macro + R2 (128) -> XL KombiD InfXR  (Inferno X-Ray: 2,1,4 -> DB3 -> 2,1 -> DB4 -> J2 -> F4 -> BF1 -> J2 -> 2,1 -> X-Ray)
  Slot 8: Macro + L2 (64)  -> XL Scorp UniXR   (Universal X-Ray: 2,1,4 -> DB3 -> 2,1 -> BF1 -> J2 -> 2,1 -> X-Ray)

Trigger-Belegung im 6-Slot Block (Macro + Taste):
-------------------------------------------------
  Slot 1: B3 (4)   -> XL Scorp 214 0B
  Slot 2: B4 (8)   -> XL Scorp 9f 114
  Slot 3: R1 (32)  -> XL Scorp Ninj 0B
  Slot 4: B1 (1)   -> XL Scorp HF Aura
  Slot 5: B2 (2)   -> XL Scorp Inf 0B
  Slot 6: R2 (128) -> XL Scorp UniXR

Feintuning-Tipps (MKXL Trainingsmodus):
---------------------------------------
- Teleport (DB3) -> Follow-up: Standard-Wait ist 566644 us (34f) fuer normalen DB3 und
  633308 us (38f) fuer EX DB3 vor einem Run. Falls 2,1 oder der Run zu frueh/spaet ansetzt,
  in 2-Frame-Schritten (+/-33332 us) nachjustieren.
- Hellfire Fireball Run Cancel (Datei 14): DB1 wird 10f (166660 us) gehalten und danach per
  F, F+R2 (8f) abgebrochen. Je nach Entfernung die Run-Dauer (133328 us = 8f) anpassen.
- Toasty! Klassic Fatality (19d): Block (R2) wird automatisch waehrend U, U gehalten, damit
  Scorpion nicht hochspringt, und vor 2 (Dreieck) sauber losgelassen.
- MKXL Einstellungen: Release Check (Negative Edge) AUS, Input Shortcuts AUS/AN nach Vorliebe
  (empfohlen: AUS fuer saubere DB3 vs. DB4 Trennung in Hellfire/Inferno).

Brutality-Bedingungen (MKXL):
-----------------------------
  16  Get Over Here   (Alle)     : >50% HP, letzter Treffer = EX Double Spear + MB (BF1+R2, R2)
  17a Shirai Ryu Fire (Alle)     : letzter Treffer = Air Flameport EX (Air DB3+R2)
  17b Just A Scratch  (Ninjutsu) : 3x Downfall (B4) im Match treffen, letzter Treffer = F2
  17c Nether Hole     (Hellfire) : Flame Aura (DB4) aktiv, Fullscreen, letzter Treffer = DB1 / EX DB1
  17d Little Devil    (Inferno)  : DB1, DB2 & DB4 je 1x im Match treffen, letzter Treffer = DB4

Import-Hinweis:
---------------
- Einzelne Combo: Inhalt einer Datei aus einzel_advanced/ kopieren und im GP2040-CE Web-Configurator
  (http://192.168.7.1) unter Add-Ons Configuration -> Input Macro -> [Slot] -> Advanced einfuegen.
- Backup-Block: In der exportierten .gp2040-Datei den bestehenden "macro"-Block ersetzen und mit
  aktiviertem "Add-Ons"-Haekchen wieder importieren.

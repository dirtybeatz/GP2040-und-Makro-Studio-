GP2040-CE - MKXL Cassie Cage (Alle 3 Variationen P1 + Kombi A-D, 16,666 ms = 1 Frame)
=====================================================================================

WICHTIGE MKXL-STEUERUNG (im Vergleich zu MK11):
-----------------------------------------------
1. EX / Enhance (Meter Burn) liegt in MKXL auf R2 (Block = 128) und wird GLEICHZEITIG
   mit der letzten Special-Taste gedrueckt (z. B. EX Nut Buster = B, D, 3+R2), NICHT R1!
2. Getaway Flip (DB2 / EX Power Flip = DB2+R2) ist Cassies universeller Haupt-Launcher
   in MKXL — danach folgt fast immer ein Run Cancel (F, F + R2) in 2,1,2 oder B1,2!
3. Run-Input in MKXL = F, F + R2 (erfordert Ausdauerleiste).
4. X-Ray ("Testi-Kill") = L2 + R2 (192, Online-Safe Doppel-Tap).
5. Variation-Spezialmoves:
   - Universal : Single Shot (BF1), Glow Kick (BF4), Getaway Flip (DB2), Kick Abuse (DF1)
   - Hollywood : Nut Kracker (BD3 / EX BD3+R2), Air Akimbo ((Air) BF1 / EX BF1+R2)
   - Brawler   : Take Down (BF3 / EX BF3+R2), Bow Breaker (DBF2 / EX DBF2+R2), Air Power Slam ((Air) D+L1)
   - Spec Ops  : Air Assault (DD1 / EX Target Paint = DD1+R2), The American Way (DB1)

Inhalt (42 Dateien, 100% exaktes 16666-us Frame-Raster):
--------------------------------------------------------
- einzel_advanced/
    01 - 08  : Universal Midscreen-BnBs (B1,2 / 1,2,3 / 2,4,2 / F3,4 / F2,4 / NJP -> Getaway Flip DB2 -> Run -> 2,1,2 -> Glow Kick BF4) & X-Ray L2+R2
    09 - 12  : Hollywood Variation (0-Bar & 1-Bar Nut Kracker/Nut Buster BD3 Restand, Low DF1 Kick Abuse Starter & Corner 2,1,U4 Loop)
    13 - 15b : Brawler (Take Down BF3, EX Bone Breaker DBF2+R2, Air Power Slam EX D+L1) & Spec Ops (EX Target Paint DD1+R2 Setup)
    16 - 17d : Alle 5 offiziellen MKXL Brutalities (Between The Eyes, Hats Off, Pop Goes, Beatdown, Half Day?)
    18a - 18f: 6 Instant Specials (EX Power Flip DB2+R2, EX Diving Glow Kick BF4+R2, EX Akimbo BF1+R2, EX Nut Buster BD3+R2, EX Bone Breaker DBF2+R2, The American Way DB1)
    19a - 19c: Fatality 1 (Bubble Head, Mitte: F,D,B,F,1), Fatality 2 (Selfie, Nah: D,F,D,B,4) & Stage Fatality (Nah: D,D,B,F,2)
    20 - 23  : Die 4 staerksten kombinierten Super-Combos (Kombi A - D, P1)
- supercombos_p2/ -> P2-Versionen der 4 Super-Combos (Kombi A - D)
- CassieCage_MKXL_P1_8Slot_Kombi_MacroBlock.json    -> 8-Slot Backup-Block inkl. Kombi A, B, C & D
- CassieCage_MKXL_P1_8Slot_Standard_MacroBlock.json -> Klassischer 8-Slot Backup-Block (Universal + Hollywood + Brawler + Spec Ops)
- CassieCage_MKXL_P1_6Slot_MacroBlock.json          -> Kompakter 6-Slot Backup-Block (alle 3 Variationen)

Trigger-Belegung im 8-Slot Kombi-Block (useMacroTriggerButton: 1, macroType: 3 Hold to Repeat):
-----------------------------------------------------------------------------------------------
  Slot 1: Macro + B3 (4)   -> XL CC B12 0B     (Universal 0-Bar: B1,2 -> DB2 -> Run -> 2,1,2 -> B1,2 -> BF4)
  Slot 2: Macro + B4 (8)   -> XL CC Holly 0B   (Hollywood 0-Bar Restand: B1,2 -> DB2 -> Run -> 2,1,2 -> B1,2 -> BD3)
  Slot 3: Macro + R1 (32)  -> XL CC Brawl 0B   (Brawler 0-Bar: B1,2 -> DB2 -> Run -> 2,1,2 -> B1,2 -> BF3)
  Slot 4: Macro + L1 (16)  -> XL KombiA HlyCrn (Hollywood Corner 1-Bar: J4 ~ Air BF1 -> 2,1,U4 -> F3,4 -> DB2 -> F3,4 -> EX BD3)
  Slot 5: Macro + B1 (1)   -> XL KombiB Brl1B  (Brawler 1-Bar ~44%: J4 ~ Air EX D+L1 -> F2,4 -> DB2 -> Run -> F2,4 -> DB2 -> Run -> B1 -> DBF2)
  Slot 6: Macro + B2 (2)   -> XL KombiC Spec2B (Spec Ops 2-Bar: 4 -> EX DD1 -> 4 -> EX DD1 -> Run -> NJP -> F2,1 -> DB2 -> Run -> B1,2 -> BF4)
  Slot 7: Macro + R2 (128) -> XL KombiD HlyXR  (Hollywood Corner X-Ray: J4 ~ Air BF1 -> 2,1,U4 -> F3,4 -> DB2 -> F3,4 -> X-Ray)
  Slot 8: Macro + L2 (64)  -> XL CC UniXR      (Universal X-Ray: 2,4,2 -> F2,4 -> X-Ray)

Trigger-Belegung im 6-Slot Block (Macro + Taste):
-------------------------------------------------
  Slot 1: B3 (4)   -> XL CC B12 0B
  Slot 2: B4 (8)   -> XL CC 242 0B
  Slot 3: R1 (32)  -> XL CC Holly 0B
  Slot 4: B1 (1)   -> XL CC Brawl 0B
  Slot 5: B2 (2)   -> XL CC Spec 1B
  Slot 6: R2 (128) -> XL CC UniXR

Feintuning-Tipps (MKXL Trainingsmodus):
---------------------------------------
- Getaway Flip (DB2) -> Run -> 2,1,2: Der wichtigste Link bei Cassie! Falls 2,1,2 noch im
  Run oder zu tief trifft, passe waitDuration nach DB2 (366652 us = 22f) oder die Run-Dauer
  (133328 us = 8f) in 2-Frame-Schritten (+/-33332 us) an.
- EX Power Flip (DB2+R2) springt weiter zurueck — daher nutzt Datei 06 eine etwas laengere
  Run-Dauer (10f = 166660 us).
- Brawler Bow Breaker (DBF2): Im Gegensatz zur normalen Version trifft EX Bone Breaker (DBF2+R2)
  auch stehende Gegner mitten in einer Combo.
- Spec Ops Kombi C (Double Target Paint): Die EX-Rakete (DD1+R2) zielt automatisch auf den
  Gegner. Falls die zweite Rakete knapp zu frueh/spaet einschlaegt, waitDuration (466648 us = 28f)
  um +/-2 Frames anpassen.
- MKXL Einstellungen: Release Check (Negative Edge) AUS, Input Shortcuts AUS empfohlen.

Brutality-Bedingungen (MKXL):
-----------------------------
  16  Between The Eyes   (Alle)      : Sprungdistanz, letzter Treffer = Single Shot (BF1)
  17a Hats Off           (Alle)      : Up halten vor dem 3. Treffer von Kick Abuse (DF1)
  17b Pop Goes           (Hollywood) : Nut Kracker (BD3) im Match getroffen (1x im XL-Patch), letzter Treffer = BD3
  17c Beatdown           (Brawler)   : 3-Hit-Kombo mit Take Down (BF3) als Ender (z. B. B1,2 ~ BF3)
  17d Half Day?          (Spec Ops)  : 1x The American Way (DB1) im Match, Sprungdistanz, letzter Treffer = EX DD1+R2
  18d Eye Popper         (Secret)    : Hollywood, 6x Nut Kracker im Match, letzter Treffer = EX Nut Buster (BD3+R2)
  18f Hail to the Chief  (Secret)    : Spec Ops, First Hit + 1x DB1 getroffen, letzter Treffer = DB1

Import-Hinweis:
---------------
- Einzelne Combo: Inhalt einer Datei aus einzel_advanced/ kopieren und im GP2040-CE Web-Configurator
  (http://192.168.7.1) unter Add-Ons Configuration -> Input Macro -> [Slot] -> Advanced einfuegen.
- Backup-Block: In der exportierten .gp2040-Datei den bestehenden "macro"-Block ersetzen und mit
  aktiviertem "Add-Ons"-Haekchen wieder importieren.

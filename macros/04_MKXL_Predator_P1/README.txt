GP2040-CE - MKXL Predator (Alle 3 Variationen P1 + Kombi A-D, 16,666 ms = 1 Frame)
==================================================================================

WICHTIGE MKXL-STEUERUNG:
------------------------
1. EX / Enhance (Meter Burn) liegt in MKXL auf R2 (Block = 128) und wird GLEICHZEITIG
   mit der letzten Special-Taste gedrueckt (z. B. EX Scimitar Slam = B, F, 4+R2), NICHT R1!
2. Run-Input in MKXL = F, F + R2 (Ausdauerleiste erforderlich).
3. X-Ray ("What The Hell") = L2 + R2 (192, Doppel-Tap).
4. Plasma Caster Cancel (PCC, Hish-Qu-Ten): B, F, 3 halten -> F, F (Dash Cancel, kostet Ausdauer).

Inhalt (42 Dateien, 100% exaktes 16666-us Frame-Raster):
--------------------------------------------------------
- einzel_advanced/
    01 - 08  : Universal Midscreen-BnBs (1,2,2 / 2,1,2 / F2,1,2 / B3,1,1 Low / 3,2 / F1,2 / NJP -> EX Scimitar Slam BF4+R2 -> J3 ~ Air Smart-Disc BF2 -> Run -> Stab BF4 / 3,2,1+3 & X-Ray)
    09 - 12  : Hish-Qu-Ten Midscreen-BnBs (F2,1,2 & F1,2,U2 -> Ground Plasma DB3 0-Bar, Low B3,1,1 & 1,2 -> EX Ground Plasma DB3+R2 1-Bar)
    13 - 15b : Warrior (EX Dread Slam BF1+R2, EX Yautja Strike DB2+R2), Hunter (EX Snag DB4+R2 + Medi-Kit Heal Setup) & Hish-Qu-Ten Plasma Caster Cancel (PCC)
    16 - 17d : Alle 5 offiziellen MKXL Brutalities (Anytime, Time To Bleed, Final Kountdown, Skinned Alive, If It Bleeds)
    18a - 18f: 6 Instant Specials (EX Scimitar Slam BF4+R2, EX Dual Smart-Disc BF2+R2, EX Cloaking DD1+R2, EX Ground Plasma DB3+R2, EX Dread Launch BF1+R2, EX Snag / Self-Destruct DB4+R2)
    19a - 19c: Fatality 1 (Ghostin' Us, Nah: D,D,B,F,1), Fatality 2 (Certain Death, Mittel: D,F,B,U) & Stage Fatality (Nah: F,D,B,U)
    20 - 23  : Die 4 staerksten kombinierten Super-Combos (Kombi A - D, P1)
- supercombos_p2/ -> P2-Versionen der 4 Super-Combos (Kombi A - D)
- Predator_MKXL_P1_8Slot_Kombi_MacroBlock.json    -> 8-Slot Backup-Block inkl. Kombi A, B, C & D
- Predator_MKXL_P1_8Slot_Standard_MacroBlock.json -> Klassischer 8-Slot Backup-Block (Universal + HQT + Warrior + Hunter)
- Predator_MKXL_P1_6Slot_MacroBlock.json          -> Kompakter 6-Slot Backup-Block (alle 3 Variationen)

Trigger-Belegung im 8-Slot Kombi-Block (useMacroTriggerButton: 1, macroType: 3 Hold to Repeat):
-----------------------------------------------------------------------------------------------
  Slot 1: Macro + B3 (4)   -> XL Pred 122 1B   (Universal 1-Bar ~40%: 1,2,2 -> EX BF4 -> J3 ~ Air BF2 -> Run -> 1,2,2 -> BF4)
  Slot 2: Macro + B4 (8)   -> XL Pred Low B311 (Low 1-Bar ~43%: B3,1,1 -> EX BF4 -> J3 ~ Air BF2 -> Run -> 1,2,2 -> BF4)
  Slot 3: Macro + R1 (32)  -> XL Pred HQT 0B   (HQT 0-Bar ~30%: F2,1,2 -> B2,2 -> DB3 -> Run -> B2,2 -> BF4)
  Slot 4: Macro + L1 (16)  -> XL KombiA HQT2B  (HQT 2-Bar ~48%: F2,1 -> EX DB3 -> Run -> 1,2,2 -> EX BF4 -> D2)
  Slot 5: Macro + B1 (1)   -> XL KombiB War2B  (Warrior 2-Bar ~47%: 4 -> EX BF1 -> 4 -> EX BF4 -> J3 ~ Air BF2 -> B2,2 -> BF4)
  Slot 6: Macro + B2 (2)   -> XL KombiC WarCrn (Warrior Corner 2-Bar ~48%: 4 -> EX BF1 -> J3 -> 1,2,2 -> EX BF4 -> NJP -> 3,2,1+3)
  Slot 7: Macro + R2 (128) -> XL KombiD Hunt1B (Hunter Snag-Setup 1-Bar ~51%: 3,2,1+3 [in Far-Snag] -> Dash -> NJP -> J3 ~ Air BF2 -> Run -> 4 -> EX BF4 -> 3,2,1+3)
  Slot 8: Macro + L2 (64)  -> XL Pred UniXR    (Universal X-Ray: F2,1,2 -> B2,2 -> EX BF4 -> NJP -> 3,2 -> X-Ray)

Trigger-Belegung im 6-Slot Block (Macro + Taste):
-------------------------------------------------
  Slot 1: B3 (4)   -> XL Pred 122 1B
  Slot 2: B4 (8)   -> XL Pred Low B311
  Slot 3: R1 (32)  -> XL Pred HQT 1B
  Slot 4: B1 (1)   -> XL Pred War 1B
  Slot 5: B2 (2)   -> XL Pred HuntHeal
  Slot 6: R2 (128) -> XL Pred UniXR

Feintuning-Tipps (MKXL Trainingsmodus):
---------------------------------------
- J3 ~ Air Smart-Disc (BF2) -> Run: Der wichtigste Link bei Predator! Falls der Run nach der
  Air Smart-Disc zu frueh startet (noch in der Landung), erhoehe waitDuration nach BF2
  (333320 us = 20f) in 2-Frame-Schritten (+33332 us).
- EX Scimitar Slam (BF4+R2) -> J3: Standard-Wait ist 533312 us (32f). Falls J3 den Gegner zu
  tief oder zu hoch trifft, in 2-Frame-Schritten (+/-33332 us) nachjustieren.
- Hunter Kombi D (Snag-Conversion): Funktioniert, sobald bereits eine Far-Snag-Falle (DB4, F)
  hinter dem Gegner liegt — 3,2,1+3 wirft ihn direkt in die Falle, danach folgt der Rest der Combo.
- HQT Plasma Caster Cancel (15b): BF3 wird 8f (133328 us) gehalten und per F, F abgebrochen.
  Falls der Schuss noch nicht abgebrochen wird, Haltezeit auf 10f (166660 us) erhoehen.
- MKXL Einstellungen: Release Check (Negative Edge) AUS, Input Shortcuts AUS empfohlen.

Brutality-Bedingungen (MKXL):
-----------------------------
  16  Anytime         (Alle)        : Hold Down beim Ausloesen des letzten Treffers mit X-Ray (L2+R2)
  17a Time To Bleed   (Alle)        : Hold Up beim letzten Treffer mit Wurf (L1 oder 1+3)
  17b Final Kountdown (Warrior)     : Letzter Treffer = Self-Detonate (DB4) oder Self-Destruct (DB4+R2)
  17c Skinned Alive   (Hunter)      : Letzter Treffer = Snag (DB4) oder Trap (DB4+R2)
  17d If It Bleeds    (Hish-Qu-Ten) : Letzter Treffer = Plasma Shot (BF3)

Import-Hinweis:
---------------
- Einzelne Combo: Inhalt einer Datei aus einzel_advanced/ kopieren und im GP2040-CE Web-Configurator
  (http://192.168.7.1) unter Add-Ons Configuration -> Input Macro -> [Slot] -> Advanced einfuegen.
- Backup-Block: In der exportierten .gp2040-Datei den bestehenden "macro"-Block ersetzen und mit
  aktiviertem "Add-Ons"-Haekchen wieder importieren.

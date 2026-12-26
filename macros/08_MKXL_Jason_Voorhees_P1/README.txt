GP2040-CE - MKXL Jason Voorhees (Alle 3 Variationen P1 + Kombi A-D, 16,666 ms = 1 Frame)
========================================================================================

WICHTIGE MKXL-STEUERUNG:
------------------------
1. EX / Enhance (Meter Burn) = R2 (128), gleichzeitig mit der letzten Special-Taste gedrueckt.
2. Run-Input = F, F + R2 (erfordert Ausdauerleiste).
3. X-Ray ("The Horror") = L2 + R2 (192, Online-Safe Doppel-Tap).
4. Automatischer Seitenwechsel in Datei 14 (Relentless EX Lake Mist DB3+R2):
   Nach dem Teleport hinter den Gegner spiegelt das Makro alle physischen Links/Rechts-Richtungen
   (262144 <-> 524288) automatisch fuer B1,2,2 -> 1,1,1 ~ Tight Squeeze (DBF2).
5. Variations-Specials:
   - Universal   : Shoulder Push (BF3 / EX BF3+R2)
   - Slasher     : Machete Toss (BF1 / EX BF1+R2), Psycho Slash (DF1 / EX DF1+R2), Bloodlust (DD3)
   - Relentless  : Choke (DF1 / EX DF1+R2), Tight Squeeze (DBF2 / EX DBF2+R2), Lake Mist (DB3 / EX DB3+R2), Pursuit (DD4)
   - Unstoppable : Choke (DF1), Tight Squeeze (DBF2), Rise/Heal (DD3 / EX DD3+R2), Punishment (DD4 / EX DD4+R2)

Inhalt (42 Dateien, 100% exaktes 16666-us Frame-Raster):
--------------------------------------------------------
- einzel_advanced/
    01 - 08  : Universal & Grappler Midscreen-BnBs (B1,2,2-Loops, 3,2,U1, B3,U1, 1,1,1, NJP) & X-Ray
    09 - 12  : Slasher Variation (F4,2 Machete-Loops, Psycho Slash DF1 [EX] & Corner 3,2,U1)
    13 - 15b : Relentless (Tight Squeeze DBF2, EX Lake Mist Flip) & Unstoppable (Punishment DD4, Rise Heal)
    16 - 17d : 5 Brutalities (Go To Hell, Blood Bath, Blunt Trauma, Head Spin, Machete Toss)
    18a - 18f: 6 Instant Specials (EX BF3+R2, EX DF1+R2, EX DBF2+R2, EX BF1+R2, EX DB3+R2, DD3)
    19a - 19c: Fatality 1 (Kill For Mother, Mittel: D,F,D,F,2), Fatality 2 (Sleeping Bag Killer, Mittel: D,B,F,4+R2) & Stage Fatality (Nah: D,B,F,F)
    20 - 23  : Die 4 staerksten kombinierten Super-Combos (Kombi A - D, P1)
- supercombos_p2/ -> P2-Versionen der 4 Super-Combos (Kombi A - D)
- JasonVoorhees_MKXL_P1_8Slot_Kombi_MacroBlock.json
- JasonVoorhees_MKXL_P1_8Slot_Standard_MacroBlock.json
- JasonVoorhees_MKXL_P1_6Slot_MacroBlock.json

Feintuning-Tipps (MKXL Trainingsmodus):
---------------------------------------
- B1,2,2 -> B1,2,2 / F4,2 -> F4,2 Loops: Standard-Wait ist 20f - 22f (333320 - 366652 us).
  Falls der zweite Starter knapp zu frueh ansetzt, um +33332 us (+2 Frames) erhoehen.
- Tight Squeeze (DBF2): Release Check (Negative Edge) unbedingt AUS schalten, damit DBF2 nach
  1,1,1 nicht versehentlich als Choke (DF1) ausloest.
- Sleeping Bag Killer (19b): Drueckt 4+R2 (130) gleichzeitig als finalen Input (mittlere Distanz).
  Hinweis: Exakte Brutality-Bedingungen im MKXL Move-List-Menue pruefen.

Import-Hinweis:
---------------
- Einzelne Combo: Inhalt einer JSON aus einzel_advanced/ kopieren und im GP2040-CE Web-Configurator
  (http://192.168.7.1) unter Add-Ons Configuration -> Input Macro -> [Slot] -> Advanced einfuegen.
- Backup-Block: In der exportierten .gp2040-Datei den bestehenden "macro"-Block ersetzen und mit
  aktiviertem "Add-Ons"-Haekchen wieder importieren.

#!/usr/bin/env node
/**
 * GP2040-CE Shared Macro Validator (Node.js CLI + Browser UMD)
 *
 * Prüft JSON-Syntax, GP2040-CE-Makrostruktur und SOCD-Konflikte (L+R / U+D).
 * Im Browser stellt die Datei `window.GP2040MacroValidator` bereit
 * (wird u. a. von gp2040-ce-macros-offline.html automatisch genutzt).
 *
 * Beispiele (Node.js):
 *   node tools/macro-validator.js --macros-dir macros --all-json
 *   node tools/macro-validator.js --macros-dir Makros
 *   node tools/macro-validator.js --macros-dir macros --warn-socd
 *   node tools/macro-validator.js --all-json --strict
 */
(function (root, factory) {
  'use strict';
  const api = factory();
  if (typeof module === 'object' && module.exports) {
    module.exports = api;
  }
  if (root && typeof root === 'object') {
    root.GP2040MacroValidator = api;
  }
})(typeof globalThis !== 'undefined' ? globalThis : (typeof window !== 'undefined' ? window : this), function () {
  'use strict';

  const VERSION = '1.0.0';
  const DEFAULT_MAX_LINES = 30;
  const MAX_UINT32 = 0xFFFFFFFF;
  const MAX_LABEL_LEN = 64;

  const MASK = Object.freeze({
    B1: 1 << 0,
    B2: 1 << 1,
    B3: 1 << 2,
    B4: 1 << 3,
    L1: 1 << 4,
    R1: 1 << 5,
    L2: 1 << 6,
    R2: 1 << 7,
    S1: 1 << 8,
    S2: 1 << 9,
    L3: 1 << 10,
    R3: 1 << 11,
    A1: 1 << 12,
    A2: 1 << 13,
    UP: 1 << 16,     // 65536
    DOWN: 1 << 17,   // 131072
    LEFT: 1 << 18,   // 262144
    RIGHT: 1 << 19   // 524288
  });

  /**
   * Erkennt gängige GP2040-CE-JSON-Formate und liefert die enthaltene macroList.
   */
  function extractMacroList(data) {
    if (!data || typeof data !== 'object') return null;
    if (Array.isArray(data)) {
      if (data.length === 0) return { format: 'array', macroList: [] };
      const looksLikeMacros = data.every(
        (item) => item && typeof item === 'object' && (Array.isArray(item.macroInputs) || 'macroLabel' in item || 'macroType' in item)
      );
      return looksLikeMacros ? { format: 'array', macroList: data } : null;
    }
    if (Array.isArray(data.macroList)) {
      return { format: 'macroAddonOptions', macroList: data.macroList };
    }
    if (data.macroOptions && Array.isArray(data.macroOptions.macroList)) {
      return { format: 'fleetBackup', macroList: data.macroOptions.macroList };
    }
    if (data.getMacroAddonOptions && Array.isArray(data.getMacroAddonOptions.macroList)) {
      return { format: 'hubBackup', macroList: data.getMacroAddonOptions.macroList };
    }
    if (Array.isArray(data.macroInputs)) {
      return { format: 'singleMacro', macroList: [data] };
    }
    return null;
  }

  /**
   * Prüft eine einzelne Bitmask auf gleichzeitige Gegenrichtungen (SOCD).
   */
  function checkSocdMask(mask) {
    const conflicts = [];
    if (!Number.isFinite(mask) || mask < 0) return conflicts;
    const u = mask >>> 0;
    if ((u & MASK.LEFT) !== 0 && (u & MASK.RIGHT) !== 0) conflicts.push('LEFT+RIGHT');
    if ((u & MASK.UP) !== 0 && (u & MASK.DOWN) !== 0) conflicts.push('UP+DOWN');
    return conflicts;
  }

  /**
   * Validiert bereits geparste JSON-Daten (auch direkt aus dem Browser aufrufbar).
   * @param {any} data
   * @param {object} [options]
   * @param {number} [options.maxLines=30]
   * @param {boolean} [options.socdAsWarning=false]
   * @param {boolean} [options.requireMacroFormat=false]
   */
  function validateData(data, options) {
    const opts = options && typeof options === 'object' ? options : {};
    const maxLines = Number.isInteger(opts.maxLines) && opts.maxLines > 0 ? opts.maxLines : DEFAULT_MAX_LINES;
    const socdAsWarning = Boolean(opts.socdAsWarning);
    const requireMacroFormat = Boolean(opts.requireMacroFormat);

    const errors = [];
    const warnings = [];
    let socdConflicts = 0;
    let totalSteps = 0;

    const extracted = extractMacroList(data);
    if (!extracted) {
      if (requireMacroFormat) {
        errors.push('Kein erkanntes GP2040-CE-Makroformat (erwartet macroList oder macroInputs).');
      }
      return {
        valid: errors.length === 0,
        isMacroFile: false,
        format: null,
        slots: 0,
        steps: 0,
        socdConflicts: 0,
        errors,
        warnings
      };
    }

    const { macroList, format } = extracted;

    macroList.forEach((slot, sIdx) => {
      const slotNum = sIdx + 1;
      if (!slot || typeof slot !== 'object' || Array.isArray(slot)) {
        errors.push(`Slot #${slotNum}: Eintrag ist kein JSON-Objekt.`);
        return;
      }

      const rawLabel = typeof slot.macroLabel === 'string' ? slot.macroLabel.trim() : '';
      const slotTag = rawLabel ? `Slot #${slotNum} ("${rawLabel}")` : `Slot #${slotNum}`;

      if ('macroLabel' in slot && typeof slot.macroLabel !== 'string') {
        errors.push(`${slotTag}: macroLabel muss ein String sein.`);
      } else if (typeof slot.macroLabel === 'string' && slot.macroLabel.length > MAX_LABEL_LEN) {
        warnings.push(`${slotTag}: macroLabel ist ${slot.macroLabel.length} Zeichen lang (empfohlen <= ${MAX_LABEL_LEN}).`);
      }

      if ('macroType' in slot && slot.macroType !== undefined && slot.macroType !== null) {
        const mt = Number(slot.macroType);
        if (!Number.isInteger(mt) || ![1, 2, 3].includes(mt)) {
          warnings.push(`${slotTag}: ungewöhnlicher macroType (${slot.macroType}, Standard ist 1, 2 oder 3).`);
        }
      }

      if ('macroTriggerButton' in slot && slot.macroTriggerButton !== undefined && slot.macroTriggerButton !== null) {
        const tb = Number(slot.macroTriggerButton);
        if (!Number.isInteger(tb) || tb < 0 || tb > MAX_UINT32) {
          errors.push(`${slotTag}: ungültiger macroTriggerButton (${slot.macroTriggerButton}).`);
        }
      }

      if (!('macroInputs' in slot) || slot.macroInputs === undefined || slot.macroInputs === null) {
        if (slot.enabled) {
          warnings.push(`${slotTag}: aktiviert, aber ohne macroInputs.`);
        }
        return;
      }

      if (!Array.isArray(slot.macroInputs)) {
        errors.push(`${slotTag}: macroInputs muss ein Array sein.`);
        return;
      }

      if (slot.macroInputs.length > maxLines) {
        warnings.push(`${slotTag}: ${slot.macroInputs.length} Steps überschreiten das Standard-Limit von ${maxLines} Zeilen.`);
      }

      if (slot.enabled && slot.macroInputs.length === 0) {
        warnings.push(`${slotTag}: aktiviert, aber macroInputs ist leer.`);
      }

      slot.macroInputs.forEach((step, iIdx) => {
        totalSteps++;
        const stepTag = `${slotTag}, Step #${iIdx + 1}`;

        if (!step || typeof step !== 'object' || Array.isArray(step)) {
          errors.push(`${stepTag}: Step ist kein JSON-Objekt.`);
          return;
        }

        const mask = Number(step.buttonMask ?? 0);
        const dur = Number(step.duration ?? 0);
        const wait = Number(step.waitDuration ?? 0);

        if (!Number.isInteger(mask) || mask < 0 || mask > MAX_UINT32) {
          errors.push(`${stepTag}: ungültige buttonMask (${step.buttonMask}).`);
        } else {
          const conflicts = checkSocdMask(mask);
          if (conflicts.length > 0) {
            socdConflicts += conflicts.length;
            const msg = `${stepTag}: SOCD-Konflikt (${conflicts.join(', ')}) in buttonMask=${mask}.`;
            if (socdAsWarning) warnings.push(msg);
            else errors.push(msg);
          }
        }

        if (!Number.isInteger(dur) || dur < 0 || dur > MAX_UINT32) {
          errors.push(`${stepTag}: ungültige duration (${step.duration}, erwartet Ganzzahl in µs >= 0).`);
        }
        if (!Number.isInteger(wait) || wait < 0 || wait > MAX_UINT32) {
          errors.push(`${stepTag}: ungültige waitDuration (${step.waitDuration}, erwartet Ganzzahl in µs >= 0).`);
        }

        if (dur === 0 && wait === 0) {
          warnings.push(`${stepTag}: duration und waitDuration sind beide 0 µs (wirkungsloser Step).`);
        }
      });
    });

    return {
      valid: errors.length === 0,
      isMacroFile: true,
      format,
      slots: macroList.length,
      steps: totalSteps,
      socdConflicts,
      errors,
      warnings
    };
  }

  /**
   * Parst einen JSON-Text und validiert optional direkt als Makro.
   */
  function validateJsonText(text, options) {
    const raw = String(text ?? '');
    if (raw.charCodeAt(0) === 0xFEFF) {
      return {
        valid: false,
        isMacroFile: false,
        format: null,
        slots: 0,
        steps: 0,
        socdConflicts: 0,
        errors: ['UTF-8 BOM (\\uFEFF) am Dateianfang gefunden — bitte als UTF-8 ohne BOM speichern.'],
        warnings: []
      };
    }
    let parsed;
    try {
      parsed = JSON.parse(raw);
    } catch (err) {
      return {
        valid: false,
        isMacroFile: false,
        format: null,
        slots: 0,
        steps: 0,
        socdConflicts: 0,
        errors: [`JSON-Syntaxfehler: ${err.message}`],
        warnings: []
      };
    }
    return validateData(parsed, options);
  }

  return {
    VERSION,
    DEFAULT_MAX_LINES,
    MASK,
    extractMacroList,
    checkSocdMask,
    validateData,
    validateJsonText
  };
});

// ===== NODE.JS CLI =====
if (typeof module === 'object' && module.exports && typeof require === 'function' && require.main === module) {
  (function runCli() {
    'use strict';
    const fs = require('fs');
    const path = require('path');
    const validator = module.exports;

    const IGNORED_DIRS = new Set([
      '.git',
      'node_modules',
      'build',
      '_site',
      'dist',
      '.venv',
      '__pycache__',
      'backups',
      'downloads',
      '.gradle'
    ]);

    const IS_GHA = process.env.GITHUB_ACTIONS === 'true';

    function escapeGha(msg) {
      return String(msg).replace(/%/g, '%25').replace(/\r/g, '%0D').replace(/\n/g, '%0A');
    }

    function reportError(relFile, msg) {
      if (IS_GHA && relFile) {
        console.log(`::error file=${escapeGha(relFile)}::${escapeGha(msg)}`);
      }
      console.error(`[FEHLER] ${relFile ? relFile + ': ' : ''}${msg}`);
    }

    function reportWarning(relFile, msg) {
      if (IS_GHA && relFile) {
        console.log(`::warning file=${escapeGha(relFile)}::${escapeGha(msg)}`);
      } else if (IS_GHA) {
        console.log(`::warning::${escapeGha(msg)}`);
      }
      console.warn(`[WARN]   ${relFile ? relFile + ': ' : ''}${msg}`);
    }

    function printHelp() {
      console.log([
        `GP2040-CE Macro Validator v${validator.VERSION}`,
        '',
        'Verwendung:',
        '  node tools/macro-validator.js [Optionen] [datei.json ...]',
        '',
        'Optionen:',
        '  --macros-dir <ordner>  Prüft alle .json-Dateien im Ordner (Syntax + Makro + SOCD)',
        '                         Kann mehrfach angegeben werden.',
        '  --all-json             Prüft zusätzlich die JSON-Syntax aller .json-Dateien im Repo',
        '  --root <ordner>        Basisordner für --all-json (Standard: aktuelles Verzeichnis)',
        '  --max-lines <zahl>     Warn-Limit für Steps pro Slot (Standard: 30)',
        '  --warn-socd            SOCD-Konflikte als Warnung statt als Fehler werten',
        '  --strict               Auch Warnungen als Fehler werten (Exit-Code 1)',
        '  --quiet                Nur Fehler, Warnungen und Zusammenfassung ausgeben',
        '  -h, --help             Diese Hilfe anzeigen'
      ].join('\n'));
    }

    const args = process.argv.slice(2);
    const macrosDirs = [];
    const positionalFiles = [];
    let allJson = false;
    let rootDir = process.cwd();
    let maxLines = validator.DEFAULT_MAX_LINES;
    let socdAsWarning = false;
    let strict = false;
    let quiet = false;

    for (let i = 0; i < args.length; i++) {
      const a = args[i];
      if (a === '-h' || a === '--help') {
        printHelp();
        process.exit(0);
      } else if (a === '--macros-dir') {
        const val = args[++i];
        if (!val) {
          reportError('', 'Fehlender Pfad nach --macros-dir.');
          process.exit(2);
        }
        macrosDirs.push(val);
      } else if (a.startsWith('--macros-dir=')) {
        const val = a.slice('--macros-dir='.length);
        if (!val) {
          reportError('', 'Fehlender Pfad nach --macros-dir=.');
          process.exit(2);
        }
        macrosDirs.push(val);
      } else if (a === '--all-json') {
        allJson = true;
      } else if (a === '--root') {
        const val = args[++i];
        if (!val) {
          reportError('', 'Fehlender Pfad nach --root.');
          process.exit(2);
        }
        rootDir = path.resolve(val);
      } else if (a.startsWith('--root=')) {
        rootDir = path.resolve(a.slice('--root='.length));
      } else if (a === '--max-lines') {
        maxLines = Number(args[++i]);
      } else if (a.startsWith('--max-lines=')) {
        maxLines = Number(a.slice('--max-lines='.length));
      } else if (a === '--warn-socd') {
        socdAsWarning = true;
      } else if (a === '--strict') {
        strict = true;
      } else if (a === '--quiet') {
        quiet = true;
      } else if (a.startsWith('-')) {
        reportError('', `Unbekannte Option: ${a} (nutze --help).`);
        process.exit(2);
      } else {
        positionalFiles.push(a);
      }
    }

    if (!Number.isInteger(maxLines) || maxLines <= 0) {
      reportError('', '--max-lines muss eine positive Ganzzahl sein.');
      process.exit(2);
    }

    if (macrosDirs.length === 0 && positionalFiles.length === 0 && !allJson) {
      printHelp();
      process.exit(0);
    }

    function walkJson(dirPath, outList) {
      let entries;
      try {
        entries = fs.readdirSync(dirPath, { withFileTypes: true });
      } catch (err) {
        reportError(path.relative(rootDir, dirPath), `Ordner nicht lesbar: ${err.message}`);
        return;
      }
      entries.sort((a, b) => a.name.localeCompare(b.name));
      for (const entry of entries) {
        if (entry.isDirectory()) {
          if (IGNORED_DIRS.has(entry.name)) continue;
          walkJson(path.join(dirPath, entry.name), outList);
        } else if (entry.isFile() && entry.name.toLowerCase().endsWith('.json')) {
          outList.push(path.join(dirPath, entry.name));
        }
      }
    }

    const toRel = (absPath) => path.relative(process.cwd(), absPath).split(path.sep).join('/');

    // Map: absPath -> { checkMacro: boolean }
    const targets = new Map();

    for (const dirArg of macrosDirs) {
      const absDir = path.resolve(dirArg);
      if (!fs.existsSync(absDir) || !fs.statSync(absDir).isDirectory()) {
        reportWarning('', `Makro-Ordner nicht gefunden (übersprungen): ${dirArg}`);
        continue;
      }
      const found = [];
      walkJson(absDir, found);
      for (const f of found) {
        targets.set(f, { checkMacro: true });
      }
    }

    for (const fileArg of positionalFiles) {
      const absFile = path.resolve(fileArg);
      if (!fs.existsSync(absFile) || !fs.statSync(absFile).isFile()) {
        reportError(fileArg, 'Datei nicht gefunden.');
        process.exit(1);
      }
      targets.set(absFile, { checkMacro: true });
    }

    if (allJson) {
      const found = [];
      walkJson(rootDir, found);
      for (const f of found) {
        if (!targets.has(f)) {
          targets.set(f, { checkMacro: false });
        }
      }
    }

    let checkedFiles = 0;
    let macroFiles = 0;
    let totalErrors = 0;
    let totalWarnings = 0;
    let totalSocd = 0;

    const sortedPaths = Array.from(targets.keys()).sort((a, b) => toRel(a).localeCompare(toRel(b)));

    for (const absPath of sortedPaths) {
      const rel = toRel(absPath);
      const { checkMacro } = targets.get(absPath);
      checkedFiles++;

      let rawText;
      try {
        rawText = fs.readFileSync(absPath, 'utf8');
      } catch (err) {
        reportError(rel, `Datei konnte nicht gelesen werden: ${err.message}`);
        totalErrors++;
        continue;
      }

      if (rawText.charCodeAt(0) === 0xFEFF) {
        reportError(rel, 'UTF-8 BOM am Dateianfang gefunden — bitte als UTF-8 ohne BOM speichern.');
        totalErrors++;
        continue;
      }

      let parsed;
      try {
        parsed = JSON.parse(rawText);
      } catch (err) {
        reportError(rel, `JSON-Syntaxfehler: ${err.message}`);
        totalErrors++;
        continue;
      }

      if (!checkMacro) {
        if (!quiet) console.log(`[OK]     ${rel} (JSON)`);
        continue;
      }

      const res = validator.validateData(parsed, { maxLines, socdAsWarning, requireMacroFormat: false });
      totalSocd += res.socdConflicts;
      if (res.isMacroFile) macroFiles++;

      for (const e of res.errors) {
        reportError(rel, e);
        totalErrors++;
      }
      for (const w of res.warnings) {
        reportWarning(rel, w);
        totalWarnings++;
      }

      if (res.errors.length === 0 && res.warnings.length === 0 && !quiet) {
        if (res.isMacroFile) {
          console.log(`[OK]     ${rel} (${res.format}, ${res.slots} Slots, ${res.steps} Steps)`);
        } else {
          console.log(`[OK]     ${rel} (JSON, kein Makro-Format)`);
        }
      }
    }

    console.log(
      `=== Ergebnis: ${checkedFiles} JSON geprüft (${macroFiles} Makro-Dateien) | ` +
      `${totalErrors} Fehler | ${totalWarnings} Warnungen | ${totalSocd} SOCD-Konflikte ===`
    );

    if (totalErrors > 0 || (strict && totalWarnings > 0)) {
      process.exit(1);
    }
    process.exit(0);
  })();
}

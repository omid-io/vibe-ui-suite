"use strict";
var __createBinding = (this && this.__createBinding) || (Object.create ? (function(o, m, k, k2) {
    if (k2 === undefined) k2 = k;
    var desc = Object.getOwnPropertyDescriptor(m, k);
    if (!desc || ("get" in desc ? !m.__esModule : desc.writable || desc.configurable)) {
      desc = { enumerable: true, get: function() { return m[k]; } };
    }
    Object.defineProperty(o, k2, desc);
}) : (function(o, m, k, k2) {
    if (k2 === undefined) k2 = k;
    o[k2] = m[k];
}));
var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (function(o, v) {
    Object.defineProperty(o, "default", { enumerable: true, value: v });
}) : function(o, v) {
    o["default"] = v;
});
var __importStar = (this && this.__importStar) || (function () {
    var ownKeys = function(o) {
        ownKeys = Object.getOwnPropertyNames || function (o) {
            var ar = [];
            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
            return ar;
        };
        return ownKeys(o);
    };
    return function (mod) {
        if (mod && mod.__esModule) return mod;
        var result = {};
        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
        __setModuleDefault(result, mod);
        return result;
    };
})();
Object.defineProperty(exports, "__esModule", { value: true });
exports.activate = activate;
exports.deactivate = deactivate;
const vscode = __importStar(require("vscode"));
const fs = __importStar(require("fs"));
const path = __importStar(require("path"));
const UI_FILE_REGEX = /\.(tsx|jsx|html|vue|svelte)$/i;
function copyDirRecursive(srcDir, destDir) {
    if (!fs.existsSync(srcDir))
        return 0;
    fs.mkdirSync(destDir, { recursive: true });
    let count = 0;
    for (const entry of fs.readdirSync(srcDir, { withFileTypes: true })) {
        const srcPath = path.join(srcDir, entry.name);
        const destPath = path.join(destDir, entry.name);
        if (entry.isDirectory()) {
            count += copyDirRecursive(srcPath, destPath);
        }
        else {
            fs.copyFileSync(srcPath, destPath);
            count++;
        }
    }
    return count;
}
function scanDocumentDiagnostics(doc, collection) {
    if (!UI_FILE_REGEX.test(doc.fileName)) {
        return 0;
    }
    const text = doc.getText();
    const diagnostics = [];
    // 1. Raw Unicode emojis (Error)
    const emojiRegex = /[\u{1F300}-\u{1FAFF}\u{2600}-\u{27BF}\u{2300}-\u{23FF}\u{2B50}-\u{2B55}]/gu;
    let match;
    let emojiHits = 0;
    while ((match = emojiRegex.exec(text)) !== null && emojiHits < 25) {
        const start = doc.positionAt(match.index);
        const end = doc.positionAt(match.index + match[0].length);
        const diag = new vscode.Diagnostic(new vscode.Range(start, end), 'Vibe UI: Raw Unicode emoji detected. Replace with crisp inline <svg> vector icon.', vscode.DiagnosticSeverity.Error);
        diag.source = 'Vibe UI';
        diag.code = 'no-raw-emoji';
        diagnostics.push(diag);
        emojiHits++;
    }
    // 2. Non-semantic <div onclick> / <span onclick> (Warning)
    const divOnclickRegex = /<(div|span)\b[^>]*\bon(?:click|Click)\b[^>]*>/g;
    while ((match = divOnclickRegex.exec(text)) !== null) {
        const start = doc.positionAt(match.index);
        const end = doc.positionAt(match.index + match[0].length);
        const diag = new vscode.Diagnostic(new vscode.Range(start, end), `Vibe UI: Non-semantic <${match[1]}> click handler. Use <button type="button"> or <a href="..."> for keyboard accessibility.`, vscode.DiagnosticSeverity.Warning);
        diag.source = 'Vibe UI';
        diag.code = 'semantic-clickable';
        diagnostics.push(diag);
    }
    // 3. Flat pitch-black #000000 / #0a0a0a anti-suffocating rule (Warning)
    const muddyDarkRegex = /(background(?:-color)?\s*:\s*|bg-\[)(#000000|#000\b|#0a0a0a|#09090b)/gi;
    while ((match = muddyDarkRegex.exec(text)) !== null) {
        const start = doc.positionAt(match.index);
        const end = doc.positionAt(match.index + match[0].length);
        const diag = new vscode.Diagnostic(new vscode.Range(start, end), 'Vibe UI: Flat pitch-black background detected. Prefer Light-First (#ffffff/#f8fafc) or calibrated OLED midnight (#0b0f19/#0f172a).', vscode.DiagnosticSeverity.Warning);
        diag.source = 'Vibe UI';
        diag.code = 'anti-suffocating-dark';
        diagnostics.push(diag);
    }
    // 4. Missing prefers-reduced-motion when @keyframes or transition exists (Information)
    if ((text.includes('@keyframes') || text.includes('transition:')) && !text.includes('prefers-reduced-motion')) {
        const idx = Math.max(0, text.indexOf('@keyframes'), text.indexOf('transition:'));
        const start = doc.positionAt(idx);
        const end = doc.positionAt(Math.min(text.length, idx + 16));
        const diag = new vscode.Diagnostic(new vscode.Range(start, end), 'Vibe UI: Motion detected without @media (prefers-reduced-motion: reduce) guard.', vscode.DiagnosticSeverity.Information);
        diag.source = 'Vibe UI';
        diag.code = 'reduced-motion';
        diagnostics.push(diag);
    }
    collection.set(doc.uri, diagnostics);
    return diagnostics.length;
}
function provisionFullSwarm(context) {
    if (!vscode.workspace.workspaceFolders || vscode.workspace.workspaceFolders.length === 0) {
        vscode.window.showWarningMessage('Vibe UI: Open a workspace folder first to provision agents & skills.');
        return null;
    }
    const root = vscode.workspace.workspaceFolders[0].uri.fsPath;
    const bundledAgents = path.join(context.extensionPath, 'bundled', 'agents');
    const bundledSkills = path.join(context.extensionPath, 'bundled', 'skills');
    const agentsA = copyDirRecursive(bundledAgents, path.join(root, '.agents', 'plugins', 'vibe-ui', 'agents'));
    copyDirRecursive(bundledAgents, path.join(root, '.claude', 'agents'));
    const skillsCount = copyDirRecursive(bundledSkills, path.join(root, '.agents', 'skills'));
    vscode.window.showInformationMessage(`Vibe UI Provisioned: ${agentsA} agent specs (.agents & .claude) + ${skillsCount} skill docs (.agents/skills) installed into workspace!`);
    return { agents: agentsA, skills: skillsCount, targetRoot: root };
}
function activate(context) {
    const diagnosticCollection = vscode.languages.createDiagnosticCollection('vibe-ui');
    context.subscriptions.push(diagnosticCollection);
    // Live diagnostics on active editor, editor switch, and save
    if (vscode.window.activeTextEditor) {
        scanDocumentDiagnostics(vscode.window.activeTextEditor.document, diagnosticCollection);
    }
    context.subscriptions.push(vscode.window.onDidChangeActiveTextEditor((editor) => {
        if (editor)
            scanDocumentDiagnostics(editor.document, diagnosticCollection);
    }), vscode.workspace.onDidSaveTextDocument((doc) => {
        scanDocumentDiagnostics(doc, diagnosticCollection);
    }), vscode.workspace.onDidChangeTextDocument((e) => {
        scanDocumentDiagnostics(e.document, diagnosticCollection);
    }));
    // 1. Register Webview Sidebar Provider
    const provider = new ChemistrySidebarProvider(context);
    context.subscriptions.push(vscode.window.registerWebviewViewProvider('vibe-ui.chemistryExplorer', provider));
    // 2. Register Audit Command (runs live diagnostics + reports summary)
    context.subscriptions.push(vscode.commands.registerCommand('vibe-ui.auditContrast', () => {
        const editor = vscode.window.activeTextEditor;
        if (!editor) {
            vscode.window.showWarningMessage('Vibe UI: Open an interface file (.tsx, .jsx, .html) to audit.');
            return;
        }
        const issues = scanDocumentDiagnostics(editor.document, diagnosticCollection);
        const text = editor.document.getText();
        const hasOklch = text.includes('oklch(');
        if (issues > 0) {
            vscode.window.showWarningMessage(`Vibe UI Audit: Flagged ${issues} issue(s) in Problems panel (emojis / semantics / contrast / motion).`);
        }
        else if (!hasOklch) {
            vscode.window.showInformationMessage('Vibe UI Audit: 0 issues found! Tip: consider OKLCH perceptual tokens for precision theming.');
        }
        else {
            vscode.window.showInformationMessage('Vibe UI Audit: 0 issues found & OKLCH tokens verified!');
        }
    }));
    // 3. Register Full Swarm Provisioning Command
    context.subscriptions.push(vscode.commands.registerCommand('vibe-ui.provisionWorkspace', () => {
        provisionFullSwarm(context);
    }));
    // 4. Register CLI Inspect Runner in Integrated Terminal
    context.subscriptions.push(vscode.commands.registerCommand('vibe-ui.inspectActiveFile', () => {
        const editor = vscode.window.activeTextEditor;
        if (!editor) {
            vscode.window.showWarningMessage('Vibe UI: Open an HTML/TSX file to inspect with vibe-ui-suite CLI.');
            return;
        }
        const terminal = vscode.window.createTerminal('Vibe UI Inspect');
        terminal.show(false);
        terminal.sendText(`npx --yes vibe-ui-suite inspect "${editor.document.fileName}"`, true);
    }));
    // 5. Register Workspace Adapter Command
    context.subscriptions.push(vscode.commands.registerCommand('vibe-ui.insertAdapter', async () => {
        const choice = await vscode.window.showQuickPick([
            { label: 'Cursor (.cursorrules)', description: 'Inject Vibe UI contract rules for Cursor IDE' },
            { label: 'Claude Code (CLAUDE.md)', description: 'Safely append Vibe UI rules to CLAUDE.md' },
            { label: 'Windsurf (.windsurfrules)', description: 'Inject Vibe UI contract rules for Windsurf IDE' },
            { label: 'Antigravity / Universal (AGENTS.md)', description: 'Safely append Vibe UI rules to AGENTS.md' }
        ], { placeHolder: 'Select target AI environment to provision' });
        if (!choice || !vscode.workspace.workspaceFolders) {
            return;
        }
        const root = vscode.workspace.workspaceFolders[0].uri.fsPath;
        const adapterContent = `<!-- VIBE-UI:BEGIN -->
# Vibe UI Contract
Follow strict anti-slop & Light-First guidelines:
- Zero raw unicode emojis (use inline <svg> only)
- Strict WCAG 2.2 AA contrast (>= 4.5:1 body, >= 3.0:1 headings)
- Use typed OKLCH colors, tinted glass, and [data-reveal] scroll choreography
- Structure-preserving RTL (<bdi dir="ltr"> for numbers/handles/URLs)
<!-- VIBE-UI:END -->`;
        const safeWriteWithBackup = (targetPath, filename) => {
            if (fs.existsSync(targetPath)) {
                fs.copyFileSync(targetPath, `${targetPath}.bak`);
            }
            fs.writeFileSync(targetPath, adapterContent + '\n');
            vscode.window.showInformationMessage(`Vibe UI ${filename} written (backup saved to .bak)`);
        };
        const appendIdempotent = (targetPath, filename) => {
            if (fs.existsSync(targetPath)) {
                let current = fs.readFileSync(targetPath, 'utf8');
                if (current.includes('<!-- VIBE-UI:BEGIN -->')) {
                    current = current.replace(/<!-- VIBE-UI:BEGIN -->[\s\S]*?<!-- VIBE-UI:END -->/, adapterContent);
                }
                else {
                    current = current.trimEnd() + '\n\n' + adapterContent + '\n';
                }
                fs.writeFileSync(targetPath, current);
            }
            else {
                fs.writeFileSync(targetPath, adapterContent + '\n');
            }
            vscode.window.showInformationMessage(`Vibe UI rules updated idempotently in ${filename}!`);
        };
        if (choice.label.startsWith('Cursor')) {
            safeWriteWithBackup(path.join(root, '.cursorrules'), '.cursorrules');
        }
        else if (choice.label.startsWith('Claude')) {
            appendIdempotent(path.join(root, 'CLAUDE.md'), 'CLAUDE.md');
        }
        else if (choice.label.startsWith('Windsurf')) {
            safeWriteWithBackup(path.join(root, '.windsurfrules'), '.windsurfrules');
        }
        else if (choice.label.startsWith('Antigravity')) {
            appendIdempotent(path.join(root, 'AGENTS.md'), 'AGENTS.md');
        }
    }));
    // 6. Register Open Showcase Command
    context.subscriptions.push(vscode.commands.registerCommand('vibe-ui.openShowcase', () => {
        vscode.env.openExternal(vscode.Uri.parse('https://omid-io.github.io/vibe-ui-suite/showcase/'));
    }));
}
function deactivate() { }
class ChemistrySidebarProvider {
    _context;
    constructor(_context) {
        this._context = _context;
    }
    resolveWebviewView(webviewView, _context, _token) {
        webviewView.webview.options = {
            enableScripts: true,
            localResourceRoots: [this._context.extensionUri]
        };
        webviewView.webview.html = this._getHtmlForWebview();
        webviewView.webview.onDidReceiveMessage(async (message) => {
            if (message.command === 'copy') {
                await vscode.env.clipboard.writeText(message.text);
                vscode.window.showInformationMessage(`Vibe UI: Copied ${message.name || 'content'} to clipboard!`);
            }
            else if (message.command === 'insert') {
                const editor = vscode.window.activeTextEditor;
                if (editor) {
                    await editor.edit((editBuilder) => {
                        editBuilder.insert(editor.selection.active, message.text);
                    });
                    vscode.window.showInformationMessage(`Vibe UI: Inserted ${message.name} at cursor position!`);
                }
                else {
                    await vscode.env.clipboard.writeText(message.text);
                    vscode.window.showInformationMessage(`Vibe UI: No active editor. Copied ${message.name} to clipboard!`);
                }
            }
            else if (message.command === 'provision') {
                provisionFullSwarm(this._context);
            }
            else if (message.command === 'runCommand' && typeof message.id === 'string') {
                if (message.id === 'vibe-ui.auditContrast') {
                    const editor = vscode.window.activeTextEditor;
                    if (!editor) {
                        vscode.window.showWarningMessage('Vibe UI: Open an HTML/TSX file first.');
                        return;
                    }
                    const term = vscode.window.createTerminal('Vibe UI Inspect');
                    term.show(false);
                    term.sendText(`npx --yes vibe-ui-suite inspect "${editor.document.fileName}"`, true);
                }
                else if (message.id === 'vibe-ui.initCli') {
                    const term = vscode.window.createTerminal('Vibe UI Init');
                    term.show(false);
                    term.sendText('npx --yes vibe-ui-suite init', true);
                }
                else if (message.id === 'vibe-ui.showcase') {
                    vscode.env.openExternal(vscode.Uri.parse('https://omid-io.github.io/vibe-ui-suite/showcase/'));
                }
            }
        });
    }
    _getHtmlForWebview() {
        return `<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline';">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Vibe UI Studio</title>
  <style>
    :root {
      --bg: var(--vscode-sideBar-background);
      --fg: var(--vscode-foreground);
      --border: var(--vscode-widget-border, #333);
      --btn-bg: var(--vscode-button-background);
      --btn-fg: var(--vscode-button-foreground);
      --btn-hover: var(--vscode-button-hoverBackground);
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body { font-family: var(--vscode-font-family, sans-serif); padding: 10px; color: var(--fg); background: var(--bg); font-size: 12px; }
    .tabs { display: flex; flex-wrap: wrap; gap: 4px; border-bottom: 1px solid var(--border); padding-bottom: 8px; margin-bottom: 10px; }
    .tab-btn { background: transparent; color: var(--fg); border: 1px solid transparent; padding: 4px 7px; border-radius: 4px; cursor: pointer; font-size: 11px; opacity: 0.72; }
    .tab-btn.active { opacity: 1; background: var(--border); font-weight: 600; }
    .pane { display: none; }
    .pane.active { display: block; }
    .card { border: 1px solid var(--border); border-radius: 6px; padding: 10px; margin-bottom: 8px; background: rgba(255, 255, 255, 0.02); }
    .card-title { font-weight: 600; font-size: 12px; margin-bottom: 4px; display: flex; justify-content: space-between; align-items: center; gap: 6px; }
    .tag { font-size: 10px; padding: 2px 6px; border-radius: 4px; background: var(--vscode-badge-background); color: var(--vscode-badge-foreground); white-space: nowrap; }
    .desc { font-size: 11px; opacity: 0.82; margin-bottom: 8px; line-height: 1.4; }
    .btn { background: var(--btn-bg); color: var(--btn-fg); border: none; padding: 6px 10px; border-radius: 4px; cursor: pointer; font-size: 11px; width: 100%; font-weight: 500; transition: background 0.15s; }
    .btn:hover { background: var(--btn-hover); }
    .btn-secondary { background: var(--border); color: var(--fg); margin-top: 4px; }
    .search-box { width: 100%; padding: 6px 8px; margin-bottom: 10px; border-radius: 4px; border: 1px solid var(--border); background: var(--vscode-input-background, #1e1e1e); color: var(--fg); font-size: 11px; }
    .calc-row { display: flex; align-items: center; justify-content: space-between; margin-bottom: 8px; }
    .color-input-wrapper { display: flex; align-items: center; gap: 6px; }
    input[type="color"] { border: 1px solid var(--border); border-radius: 4px; width: 28px; height: 28px; cursor: pointer; background: transparent; }
    input[type="text"].hex { border: 1px solid var(--border); border-radius: 4px; padding: 4px 6px; background: var(--vscode-input-background, #1e1e1e); color: var(--fg); font-family: monospace; font-size: 11px; width: 75px; }
    .preview-box { border: 1px solid var(--border); border-radius: 6px; padding: 12px; text-align: center; margin: 10px 0; }
    .badge-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 6px; margin-top: 8px; }
    .status-badge { padding: 4px 6px; border-radius: 4px; font-size: 10px; text-align: center; font-weight: bold; border: 1px solid transparent; }
    .pass { background: rgba(16, 185, 129, 0.15); color: #34d399; border-color: rgba(16, 185, 129, 0.3); }
    .fail { background: rgba(239, 68, 68, 0.15); color: #f87171; border-color: rgba(239, 68, 68, 0.3); }
    .ratio-display { font-size: 20px; font-weight: bold; font-family: monospace; text-align: center; margin: 6px 0; }
  </style>
</head>
<body>
  <div class="tabs">
    <button class="tab-btn active" onclick="switchTab('setup', this)">Setup</button>
    <button class="tab-btn" onclick="switchTab('patterns', this)">Patterns</button>
    <button class="tab-btn" onclick="switchTab('chemistries', this)">Chemistries</button>
    <button class="tab-btn" onclick="switchTab('contrast', this)">WCAG</button>
  </div>

  <!-- Pane 1: Workspace Provisioning & CLI -->
  <div id="pane-setup" class="pane active">
    <div class="card">
      <div class="card-title">Provision Agents & Skills <span class="tag">Offline</span></div>
      <div class="desc">Install all 7 Vibe UI agents and 6 skills directly into .agents/ and .claude/ of your open project—no terminal required.</div>
      <button class="btn" onclick="provisionWorkspace()">Install Agents & Skills to Project</button>
    </div>
    <div class="card">
      <div class="card-title">Live Editor Diagnostics <span class="tag">Auto</span></div>
      <div class="desc">Automatically flags raw emojis, non-semantic &lt;div onclick&gt;, flat #000000 dark backgrounds, and missing reduced-motion guards in Problems.</div>
      <button class="btn btn-secondary" onclick="runCmd('vibe-ui.auditContrast')">Run Full CLI Inspect on Active File</button>
    </div>
    <div class="card">
      <div class="card-title">CLI Swarm & Showcase <span class="tag">npx</span></div>
      <div class="desc">Bootstrap full MCP + CLI config or explore the live interactive matrix.</div>
      <button class="btn btn-secondary" onclick="runCmd('vibe-ui.initCli')">Run npx vibe-ui-suite init</button>
      <button class="btn btn-secondary" onclick="runCmd('vibe-ui.showcase')">Open Live Showcase</button>
    </div>
  </div>

  <!-- Pane 2: Searchable Patterns & Living Components -->
  <div id="pane-patterns" class="pane">
    <input type="text" class="search-box" id="patternSearch" placeholder="Search patterns (glass, hero, reveal, hud)..." oninput="filterPatterns(this.value)">
    <div id="patternList"></div>
  </div>

  <!-- Pane 3: Chemistries -->
  <div id="pane-chemistries" class="pane">
    <div class="card">
      <div class="card-title">Minimalist SaaS <span class="tag">B2B</span></div>
      <div class="desc">Crisp Light-First surfaces with OKLCH precision and OLED midnight secondary.</div>
      <button class="btn" onclick="copyTokens('MINIMALIST_SAAS')">Copy OKLCH Tokens</button>
    </div>
    <div class="card">
      <div class="card-title">Luxury Glass 2.0 <span class="tag">Luxury</span></div>
      <div class="desc">Warm pearl or deep midnight substrates with tinted glass and gold/emerald accents.</div>
      <button class="btn" onclick="copyTokens('LUXURY_GLASS_2')">Copy OKLCH Tokens</button>
    </div>
    <div class="card">
      <div class="card-title">Neobrutalism <span class="tag">Creative</span></div>
      <div class="desc">Saturated flat cards with hard 3px black offset geometric shadows.</div>
      <button class="btn" onclick="copyTokens('NEOBRUTALISM')">Copy OKLCH Tokens</button>
    </div>
    <div class="card">
      <div class="card-title">Swiss Editorial <span class="tag">Editorial</span></div>
      <div class="desc">Asymmetric typography-first layout with monumental clamp() display scale.</div>
      <button class="btn" onclick="copyTokens('SWISS_EDITORIAL')">Copy OKLCH Tokens</button>
    </div>
    <div class="card">
      <div class="card-title">Stripe Crisp Light <span class="tag">Docs</span></div>
      <div class="desc">Developer-first documentation layout with micro-borders and tactile CTAs.</div>
      <button class="btn" onclick="copyTokens('STRIPE_CRISP_LIGHT')">Copy OKLCH Tokens</button>
    </div>
    <div class="card">
      <div class="card-title">Apple Cupertino Fluid <span class="tag">Native</span></div>
      <div class="desc">Translucent frosted chrome, continuous squircles, and optical typography.</div>
      <button class="btn" onclick="copyTokens('APPLE_CUPERTINO')">Copy OKLCH Tokens</button>
    </div>
  </div>

  <!-- Pane 4: WCAG Contrast Calculator -->
  <div id="pane-contrast" class="pane">
    <div class="card">
      <div class="calc-row">
        <span>Background:</span>
        <div class="color-input-wrapper">
          <input type="color" id="bgColor" value="#ffffff" oninput="syncColor('bg', this.value)">
          <input type="text" class="hex" id="bgHex" value="#ffffff" oninput="syncColor('bg', this.value)">
        </div>
      </div>
      <div class="calc-row">
        <span>Foreground:</span>
        <div class="color-input-wrapper">
          <input type="color" id="fgColor" value="#0f172a" oninput="syncColor('fg', this.value)">
          <input type="text" class="hex" id="fgHex" value="#0f172a" oninput="syncColor('fg', this.value)">
        </div>
      </div>
      <div class="preview-box" id="previewBox">
        <div style="font-weight: bold; font-size: 13px;">Large Heading Text</div>
        <div style="font-size: 11px; opacity: 0.9; margin-top: 2px;">Regular body text sample preview.</div>
      </div>
      <div class="ratio-display" id="ratioText">17.9:1</div>
      <div class="badge-grid">
        <div class="status-badge" id="badgeBodyAA">Body AA (4.5)</div>
        <div class="status-badge" id="badgeHeadingAA">Large AA (3.0)</div>
        <div class="status-badge" id="badgeAAA">Body AAA (7.0)</div>
        <div class="status-badge" id="badgeLargeAAA">Large AAA (4.5)</div>
      </div>
    </div>
  </div>

  <script>
    const vscode = acquireVsCodeApi();

    function switchTab(tabId, el) {
      document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
      document.querySelectorAll('.pane').forEach(p => p.classList.remove('active'));
      if (el) el.classList.add('active');
      const pane = document.getElementById('pane-' + tabId);
      if (pane) pane.classList.add('active');
    }

    function provisionWorkspace() {
      vscode.postMessage({ command: 'provision' });
    }

    function runCmd(id) {
      vscode.postMessage({ command: 'runCommand', id });
    }

    const PATTERNS = [
      {
        id: 'tinted-glass',
        title: 'Tinted Glass Card',
        tag: 'Glass + Glow',
        desc: 'Translucent tinted glass with specular top highlight and multi-layer colored shadow.',
        code: '.vibe-tinted-glass {\\n  background: color-mix(in oklch, var(--surface, #fff) 72%, var(--brand-accent, #10b981) 8%);\\n  backdrop-filter: blur(18px) saturate(150%);\\n  border: 1px solid rgba(255, 255, 255, 0.45);\\n  box-shadow: inset 0 1px 0 rgba(255,255,255,0.55), 0 20px 48px -14px rgba(15,23,42,0.14);\\n}'
      },
      {
        id: 'scroll-reveal',
        title: 'Scroll Reveal [data-reveal]',
        tag: 'Motion',
        desc: 'Universal staggered entrance & scroll choreography with prefers-reduced-motion guard.',
        code: '[data-reveal] { opacity: 0; transform: translateY(26px) scale(0.985); transition: opacity 700ms cubic-bezier(0.16,1,0.3,1), transform 700ms cubic-bezier(0.16,1,0.3,1); transition-delay: calc(var(--stagger, 0) * 70ms); }\\n[data-reveal].is-visible { opacity: 1; transform: none; }\\n@media (prefers-reduced-motion: reduce) { [data-reveal] { opacity: 1; transform: none; transition: none; } }'
      },
      {
        id: 'tactile-bevel-cta',
        title: 'Tactile 3D-Bevel CTA',
        tag: 'Aceternity',
        desc: 'Primary button with top specular inset, bottom depth bevel, and active press scale.',
        code: '.vibe-cta-bevel {\\n  background: linear-gradient(180deg, var(--brand-primary), color-mix(in oklch, var(--brand-primary) 82%, black));\\n  box-shadow: inset 0 1px 0 rgba(255,255,255,0.25), inset 0 -3px 6px -3px rgba(0,0,0,0.22), 0 10px 28px -8px color-mix(in oklch, var(--brand-primary) 45%, transparent);\\n  transition: transform 150ms ease, filter 150ms ease;\\n}\\n.vibe-cta-bevel:active { transform: scale(0.98); }'
      },
      {
        id: 'luxe-photo-card',
        title: 'Luxe Photo Card (Hover Zoom)',
        tag: 'Showcase',
        desc: 'Photographic card with smooth image scale(1.06) hover zoom and layered lift.',
        code: '.vibe-luxe-card { overflow: hidden; border-radius: 1.35rem; transition: transform 360ms cubic-bezier(0.16,1,0.3,1), box-shadow 360ms ease; }\\n.vibe-luxe-card:hover { transform: translateY(-6px); }\\n.vibe-luxe-card img { transition: transform 640ms cubic-bezier(0.16,1,0.3,1); }\\n.vibe-luxe-card:hover img { transform: scale(1.06); }'
      },
      {
        id: 'thinking-drawer',
        title: 'Thinking Drawer (AI-Native)',
        tag: 'AI-Native',
        desc: 'Collapsible AI reasoning drawer with zero-JS CSS grid transition.',
        code: '<AiThinkingDrawer title="Reasoning DAG" durationMs={120} />'
      },
      {
        id: 'telemetry-hud',
        title: 'Telemetry HUD',
        tag: 'Metrics',
        desc: 'LTR-isolated technical metric HUD with micro-borders for latency and status.',
        code: '<TelemetryHud metrics={[{ label: "Latency", value: "38ms" }, { label: "WCAG", value: "4.8:1", unit: "AA" }]} />'
      }
    ];

    function renderPatterns(query) {
      const q = (query || '').trim().toLowerCase();
      const container = document.getElementById('patternList');
      const filtered = PATTERNS.filter(p => !q || p.title.toLowerCase().includes(q) || p.tag.toLowerCase().includes(q) || p.desc.toLowerCase().includes(q));
      container.innerHTML = filtered.map(p => \`
        <div class="card">
          <div class="card-title">\${p.title} <span class="tag">\${p.tag}</span></div>
          <div class="desc">\${p.desc}</div>
          <button class="btn" onclick="insertPattern('\${p.id}')">Insert at Cursor</button>
          <button class="btn btn-secondary" onclick="copyPattern('\${p.id}')">Copy Snippet</button>
        </div>
      \`).join('');
    }

    function filterPatterns(val) { renderPatterns(val); }
    function insertPattern(id) {
      const item = PATTERNS.find(p => p.id === id);
      if (item) vscode.postMessage({ command: 'insert', name: item.title, text: item.code });
    }
    function copyPattern(id) {
      const item = PATTERNS.find(p => p.id === id);
      if (item) vscode.postMessage({ command: 'copy', name: item.title, text: item.code });
    }

    const TOKENS = {
      MINIMALIST_SAAS: \`:root {\\n  --vibe-canvas: oklch(0.99 0.002 250);\\n  --vibe-surface: oklch(1.0 0 0);\\n  --vibe-border: oklch(0.90 0.01 250);\\n  --vibe-text-primary: oklch(0.15 0.02 260);\\n  --vibe-accent-primary: oklch(0.55 0.22 260);\\n}\`,
      LUXURY_GLASS_2: \`:root {\\n  --vibe-canvas: oklch(0.98 0.006 85);\\n  --vibe-surface: oklch(1.0 0.002 85 / 0.78);\\n  --vibe-border: oklch(0.88 0.02 85);\\n  --vibe-text-primary: oklch(0.18 0.02 60);\\n  --vibe-accent-primary: oklch(0.52 0.14 165);\\n}\`,
      NEOBRUTALISM: \`:root {\\n  --vibe-canvas: oklch(0.98 0.02 95);\\n  --vibe-surface: oklch(1.0 0 0);\\n  --vibe-border: oklch(0 0 0);\\n  --vibe-text-primary: oklch(0 0 0);\\n  --vibe-accent-primary: oklch(0.85 0.24 135);\\n}\`,
      SWISS_EDITORIAL: \`:root {\\n  --vibe-canvas: oklch(0.97 0.005 80);\\n  --vibe-surface: oklch(0.94 0.008 80);\\n  --vibe-border: oklch(0.15 0.01 80);\\n  --vibe-text-primary: oklch(0.12 0.01 80);\\n  --vibe-accent-primary: oklch(0.55 0.24 25);\\n}\`,
      STRIPE_CRISP_LIGHT: \`:root {\\n  --vibe-canvas: oklch(0.99 0.002 250);\\n  --vibe-surface: oklch(1.0 0 0);\\n  --vibe-border: oklch(0.90 0.01 250);\\n  --vibe-text-primary: oklch(0.18 0.02 260);\\n  --vibe-accent-primary: oklch(0.55 0.20 270);\\n}\`,
      APPLE_CUPERTINO: \`:root {\\n  --vibe-canvas: oklch(0.975 0.005 250);\\n  --vibe-surface: oklch(0.99 0.002 250 / 0.75);\\n  --vibe-border: oklch(0.88 0.005 250);\\n  --vibe-text-primary: oklch(0.15 0.01 250);\\n  --vibe-accent-primary: oklch(0.58 0.22 255);\\n}\`
    };

    function copyTokens(id) {
      vscode.postMessage({ command: 'copy', name: id, text: TOKENS[id] || id });
    }

    function hexToRgb(hex) {
      hex = hex.replace('#', '');
      if (hex.length === 3) hex = hex.split('').map(c => c + c).join('');
      const num = parseInt(hex, 16);
      return [(num >> 16) & 255, (num >> 8) & 255, num & 255];
    }

    function getLuminance(rgb) {
      const [r, g, b] = rgb.map(val => {
        const c = val / 255;
        return c <= 0.04045 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4);
      });
      return 0.2126 * r + 0.7152 * g + 0.0722 * b;
    }

    function calculateContrast() {
      const bgHex = document.getElementById('bgHex').value;
      const fgHex = document.getElementById('fgHex').value;
      try {
        const l1 = getLuminance(hexToRgb(bgHex));
        const l2 = getLuminance(hexToRgb(fgHex));
        const ratio = (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
        document.getElementById('ratioText').innerText = ratio.toFixed(1) + ':1';
        const pBox = document.getElementById('previewBox');
        pBox.style.backgroundColor = bgHex;
        pBox.style.color = fgHex;
        updateBadge('badgeBodyAA', ratio >= 4.5, 'Body AA (4.5)');
        updateBadge('badgeHeadingAA', ratio >= 3.0, 'Large AA (3.0)');
        updateBadge('badgeAAA', ratio >= 7.0, 'Body AAA (7.0)');
        updateBadge('badgeLargeAAA', ratio >= 4.5, 'Large AAA (4.5)');
      } catch (e) {}
    }

    function updateBadge(id, isPass, label) {
      const el = document.getElementById(id);
      el.className = 'status-badge ' + (isPass ? 'pass' : 'fail');
      el.innerText = (isPass ? 'PASS ' : 'FAIL ') + label;
    }

    function syncColor(type, val) {
      if (!val.startsWith('#')) val = '#' + val;
      if (type === 'bg') {
        document.getElementById('bgColor').value = val;
        document.getElementById('bgHex').value = val;
      } else {
        document.getElementById('fgColor').value = val;
        document.getElementById('fgHex').value = val;
      }
      calculateContrast();
    }

    renderPatterns('');
    calculateContrast();
  </script>
</body>
</html>`;
    }
}

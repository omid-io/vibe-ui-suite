declare module 'vscode' {
  export interface ExtensionContext {
    subscriptions: { dispose(): any }[];
    extensionUri: Uri;
    extensionPath: string;
  }

  export interface Uri {
    fsPath: string;
    scheme?: string;
  }

  export namespace Uri {
    export function parse(value: string): Uri;
    export function file(path: string): Uri;
  }

  export enum DiagnosticSeverity {
    Error = 0,
    Warning = 1,
    Information = 2,
    Hint = 3
  }

  export class Position {
    constructor(line: number, character: number);
    readonly line: number;
    readonly character: number;
  }

  export class Range {
    constructor(start: Position, end: Position);
    readonly start: Position;
    readonly end: Position;
  }

  export class Diagnostic {
    constructor(range: Range, message: string, severity?: DiagnosticSeverity);
    source?: string;
    code?: string | number;
  }

  export interface DiagnosticCollection {
    set(uri: Uri, diagnostics: Diagnostic[] | undefined): void;
    delete(uri: Uri): void;
    clear(): void;
    dispose(): void;
  }

  export namespace languages {
    export function createDiagnosticCollection(name?: string): DiagnosticCollection;
  }

  export interface Terminal {
    show(preserveFocus?: boolean): void;
    sendText(text: string, addNewLine?: boolean): void;
  }

  export namespace window {
    export function registerWebviewViewProvider(viewId: string, provider: WebviewViewProvider): any;
    export function showWarningMessage(message: string): void;
    export function showErrorMessage(message: string): void;
    export function showInformationMessage(message: string): void;
    export function showQuickPick(items: any[], options?: any): Promise<any>;
    export function createTerminal(name?: string): Terminal;
    export function onDidChangeActiveTextEditor(listener: (editor: TextEditor | undefined) => any): any;
    export const activeTextEditor: TextEditor | undefined;
  }

  export namespace commands {
    export function registerCommand(command: string, callback: (...args: any[]) => any): any;
  }

  export namespace env {
    export function openExternal(uri: Uri): Thenable<boolean>;
    export const clipboard: {
      writeText(text: string): Thenable<void>;
    };
  }

  export namespace workspace {
    export const workspaceFolders: { uri: Uri }[] | undefined;
    export function onDidSaveTextDocument(listener: (doc: TextDocument) => any): any;
    export function onDidChangeTextDocument(listener: (e: { document: TextDocument }) => any): any;
  }

  export interface TextDocument {
    uri: Uri;
    fileName: string;
    getText(): string;
    positionAt(offset: number): Position;
  }

  export interface TextEditor {
    document: TextDocument;
    selection: { active: Position };
    edit(callback: (editBuilder: any) => void): Thenable<boolean>;
  }

  export interface Webview {
    options: any;
    html: string;
    onDidReceiveMessage(callback: (message: any) => any): any;
    postMessage(message: any): Thenable<boolean>;
  }

  export interface WebviewView {
    webview: Webview;
  }

  export interface WebviewViewResolveContext {}
  export interface CancellationToken {}

  export interface WebviewViewProvider {
    resolveWebviewView(
      webviewView: WebviewView,
      context: WebviewViewResolveContext,
      token: CancellationToken
    ): void;
  }
}

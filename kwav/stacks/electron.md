# Stack: Electron

## Detection

`electron` in `dependencies` or `devDependencies` of `package.json`. A main-process file calling `new BrowserWindow`.

## Key locations

- Main process: the file in `package.json` `main` (often `main.js`, `electron/main.ts`)
- Preload: `preload.js`/`preload.ts`
- Renderer: `src/`, `renderer/`
- Build and update: `electron-builder.yml`, `forge.config.js`, `publish` config

## Typical findings

- `nodeIntegration: true` in `webPreferences`.
- `contextIsolation: false`.
- `sandbox: false` with no reason.
- Preload exposing the whole `ipcRenderer` (`contextBridge.exposeInMainWorld('ipc', ipcRenderer)`).
- `ipcMain.handle` running paths, commands, or URLs from the renderer with no validation.
- `shell.openExternal(url)` with URLs from content.
- `webSecurity: false`, `allowRunningInsecureContent: true`.
- Loading remote URLs in a window with preload access.
- No CSP in the renderer HTML.
- Auto-update over HTTP or without code signing.

## Built-in features for permanent fixes

- **Isolation:** `contextIsolation: true`, `nodeIntegration: false`, `sandbox: true` (default in recent versions).
- **IPC:** `contextBridge` with specific functions (`saveFile(data)`), validate arguments and `event.senderFrame` in `ipcMain.handle`.
- **Navigation:** `will-navigate` and `setWindowOpenHandler` to block unexpected navigation, an allowlist for `openExternal`.
- **CSP:** a meta tag or `session.defaultSession.webRequest.onHeadersReceived`.
- **Updates:** `electron-updater` over HTTPS with signed builds (Windows/macOS code signing).
- **Fuses:** `@electron/fuses` to disable `RunAsNode` and debug features in production builds.

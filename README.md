# ClaudeUNO

Claude AI integration for LibreOffice — Writer, Calc, Impress, Draw, Math, and Base.

Select text, click **ClaudeUNO → Ask Claude**, enter your instruction, and Claude's response is inserted directly into your document.

---

## Requirements

- LibreOffice 6.0 or later (tested on 7.x and 8.x)
- Python 3 (bundled with LibreOffice — no separate install needed)
- An [Anthropic API key](https://console.anthropic.com)
- Internet access (HTTPS to `api.anthropic.com`)

No third-party Python packages are required. ClaudeUNO uses only the Python standard library.

---

## Installation

### 1. Build the `.oxt` package

```bash
python build.py
# Output: dist/ClaudeUNO.oxt
```

### 2. Install in LibreOffice

1. Open LibreOffice (any app).
2. Go to **Tools → Extension Manager…**
3. Click **Add…**
4. Navigate to `dist/ClaudeUNO.oxt` and click **Open**.
5. Accept the license prompt.
6. Restart LibreOffice when prompted.

After restarting, you will see a **ClaudeUNO** menu in the menu bar.

---

## Setup

### Option A — Environment variable (recommended)

Set `ANTHROPIC_API_KEY` in your shell or system environment before launching LibreOffice:

```bash
export ANTHROPIC_API_KEY="sk-ant-..."
```

ClaudeUNO reads this variable at runtime. The key is never written to disk.

### Option B — In-app setup

1. Click **ClaudeUNO → Setup API Key…**
2. Enter your API key (starts with `sk-ant-`).
3. Click **OK**.

The key is stored in `~/.config/ClaudeUNO/config.json` with file permissions `0600`.

---

## Usage

| App      | What gets sent as context               | Where response is inserted          |
|----------|-----------------------------------------|-------------------------------------|
| Writer   | Selected text                           | At the cursor position              |
| Calc     | Selected cell values (tab-separated)    | Cell below the selection            |
| Impress  | Text from all shapes on current slide   | New text box on the current slide   |
| Draw     | Text from selected shapes (or all)      | New text box on the current page    |
| Math     | The current formula string              | Replaces the formula                |
| Base     | Table names from the database           | Shown in dialog only (copy manually)|

### Workflow

1. Select text/cells (optional — if nothing is selected, only your instruction is sent).
2. Click **ClaudeUNO → Ask Claude**.
3. The dialog shows the active app and a preview of the selected context.
4. Type your instruction and click **OK**.
5. Claude's response appears in a dialog.
6. Click **Insert into Doc** to insert the response, or **Close** to dismiss.

---

## Configuration

The config file lives at `~/.config/ClaudeUNO/config.json`:

```json
{
  "api_key": "sk-ant-...",
  "model": "claude-sonnet-4-6",
  "max_tokens": 4096
}
```

To change the model, edit the file directly. Available models:
- `claude-haiku-4-5-20251001` — fastest, lowest cost
- `claude-sonnet-4-6` — default, balanced
- `claude-opus-4-7` — most capable, highest cost

---

## Project Structure

```
claude-uno/
├── ClaudeUNO.py              # UNO service entry point
├── Addons.xcu                # LibreOffice menu registration
├── description.xml           # Extension metadata
├── description-en-US.txt     # Extension description text
├── META-INF/
│   └── manifest.xml          # OXT package manifest
├── lib/
│   ├── claude_client.py      # Anthropic API client (urllib only)
│   ├── config_manager.py     # API key + settings storage
│   ├── context_detector.py   # Detect active app, dispatch to handlers
│   ├── dialog_helper.py      # UNO dialog utilities
│   └── handlers/
│       ├── writer_handler.py
│       ├── calc_handler.py
│       ├── impress_handler.py
│       ├── draw_handler.py
│       ├── math_handler.py
│       └── base_handler.py
├── build.py                  # Packages everything into dist/ClaudeUNO.oxt
└── README.md
```

---

## Security

- API keys set via environment variable are **never written to disk**.
- Keys stored via the Setup dialog are written to `~/.config/ClaudeUNO/config.json` with `chmod 600`.
- All API calls use HTTPS. No data is logged locally.
- The extension requests no special LibreOffice permissions beyond what UNO provides to all extensions.

---

## Troubleshooting

**Menu does not appear after install**
Restart LibreOffice. If it still doesn't appear, check **Tools → Extension Manager** to confirm ClaudeUNO is enabled.

**"No API key configured" error**
Run **ClaudeUNO → Setup API Key…** or set the `ANTHROPIC_API_KEY` environment variable before starting LibreOffice.

**API error 401**
Your API key is invalid or expired. Generate a new one at [console.anthropic.com](https://console.anthropic.com).

**Network error / timeout**
Check internet access. The extension connects to `api.anthropic.com:443`.

**Response dialog appears but Insert does nothing**
This can happen in Base (no document cursor). Copy the text from the dialog manually.

---

## License

MIT — see [LICENSE](LICENSE) for details.

---

**Owner:** Justin Garza  
**Project:** ClaudeUNO  
**Version:** 1.0.0

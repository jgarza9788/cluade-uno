"""
ClaudeUNO - LibreOffice extension for Claude AI integration.
UNO service entry point registered in META-INF/manifest.xml.
"""

import os
import sys
import uno
import unohelper
from com.sun.star.task import XJobExecutor

# Ensure lib/ is importable from any working directory
_EXT_DIR = os.path.dirname(os.path.abspath(__file__))
_LIB_DIR = os.path.join(_EXT_DIR, "lib")
if _LIB_DIR not in sys.path:
    sys.path.insert(0, _LIB_DIR)

g_ImplementationName = "com.claudeuno.ClaudeUNO"
g_ServiceNames = ("com.claudeuno.ClaudeUNO",)

ABOUT_TEXT = (
    "ClaudeUNO v1.0.0\n"
    "Claude AI integration for LibreOffice\n\n"
    "Supports: Writer, Calc, Impress, Draw, Math, Base\n\n"
    "GitHub: https://github.com/jgarza9788/claude-uno"
)


class ClaudeUNOImpl(unohelper.Base, XJobExecutor):
    def __init__(self, ctx):
        self.ctx = ctx

    def trigger(self, args):
        cmd = (args or "ask").strip()
        try:
            dispatch = {
                "ask":   self._run_ask,
                "setup": self._run_setup,
                "about": self._run_about,
            }
            handler = dispatch.get(cmd)
            if handler:
                handler()
            else:
                self._dialog().show_error("ClaudeUNO", f"Unknown command: {cmd}")
        except Exception as exc:  # noqa: BLE001
            self._dialog().show_error("ClaudeUNO — Unexpected Error", str(exc))

    # ------------------------------------------------------------------
    # Commands
    # ------------------------------------------------------------------

    def _run_setup(self):
        from config_manager import ConfigManager
        config = ConfigManager()
        dlg = self._dialog()
        current = config.get_api_key() or ""
        new_key = dlg.show_input(
            title="ClaudeUNO — Setup API Key",
            message=(
                "Enter your Anthropic API key.\n"
                "(Get one at https://console.anthropic.com)\n"
                "Key starts with  sk-ant-"
            ),
            default=current,
            password=True,
        )
        if new_key is None:
            return
        new_key = new_key.strip()
        if not new_key:
            dlg.show_error("ClaudeUNO", "API key cannot be empty.")
            return
        config.set_api_key(new_key)
        dlg.show_info("ClaudeUNO", "API key saved successfully.")

    def _run_ask(self):
        from config_manager import ConfigManager
        from context_detector import ContextDetector
        from claude_client import ClaudeClient

        dlg = self._dialog()
        config = ConfigManager()

        api_key = config.get_api_key()
        if not api_key:
            dlg.show_error(
                "ClaudeUNO — No API Key",
                "No API key configured.\n\n"
                "Go to  ClaudeUNO > Setup API Key...  to add one.",
            )
            return

        detector = ContextDetector(self.ctx)
        app_type, context_text = detector.get_context()

        hint = f"Active app: {app_type}"
        if context_text:
            preview = context_text[:120].replace("\n", " ")
            hint += f"\nSelected context: {preview}{'…' if len(context_text) > 120 else ''}"

        instruction = dlg.show_input(
            title="ClaudeUNO — Ask Claude",
            message=f"{hint}\n\nEnter your instruction:",
            default="",
        )
        if instruction is None:
            return
        instruction = instruction.strip()
        if not instruction:
            dlg.show_error("ClaudeUNO", "Please enter an instruction.")
            return

        user_message = instruction
        if context_text:
            user_message = f"{instruction}\n\n---\nDocument context:\n{context_text}"

        client = ClaudeClient(api_key, model=config.get_model())
        try:
            response = client.ask(user_message, app_type=app_type)
        except Exception as exc:  # noqa: BLE001
            dlg.show_error("ClaudeUNO — API Error", str(exc))
            return

        action = dlg.show_response("Claude's Response", response)
        if action == "insert":
            try:
                detector.insert_response(response)
            except Exception as exc:  # noqa: BLE001
                dlg.show_error("ClaudeUNO — Insert Error", str(exc))

    def _run_about(self):
        self._dialog().show_info("About ClaudeUNO", ABOUT_TEXT)

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    def _dialog(self):
        from dialog_helper import DialogHelper
        return DialogHelper(self.ctx)


# ---------------------------------------------------------------------------
# UNO registration boilerplate
# ---------------------------------------------------------------------------

def createInstance(ctx, *args):
    return ClaudeUNOImpl(ctx)


g_ImplementationHelper = unohelper.ImplementationHelper()
g_ImplementationHelper.addImplementation(
    createInstance,
    g_ImplementationName,
    g_ServiceNames,
)

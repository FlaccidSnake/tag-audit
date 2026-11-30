# -*- coding: utf-8 -*-
"""
Tag Audit Configuration Dialog
"""
from aqt import mw
from aqt.qt import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel,
    QCheckBox, QPushButton, QFrame, QGroupBox,
    QKeySequenceEdit, QKeySequence
)
from aqt.utils import tooltip

ADDON_NAME = __package__ or __name__
DEFAULT_SHORTCUT = "Ctrl+Shift+T"


def make_separator():
    sep = QFrame()
    sep.setFrameShape(QFrame.Shape.HLine)
    sep.setFrameShadow(QFrame.Shadow.Sunken)
    return sep


class TagAuditConfigDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)

        config = mw.addonManager.getConfig(ADDON_NAME) or {}
        self.abbreviate_tags = config.get("abbreviate_tags", False)
        self.shortcut = config.get("shortcut", DEFAULT_SHORTCUT)

        self.setWindowTitle("Tag Audit Configuration")
        self.setMinimumWidth(400)

        layout = QVBoxLayout()

        # Display Settings
        display_group = QGroupBox("Tag Display")
        display_layout = QVBoxLayout()

        self.abbreviate_checkbox = QCheckBox("Abbreviate tags by default")
        self.abbreviate_checkbox.setChecked(self.abbreviate_tags)
        display_layout.addWidget(self.abbreviate_checkbox)

        hint_label = QLabel(
            "<i>Shortens nested tags with 3 or more levels "
            "(e.g., parent::(...)::child).</i>"
        )
        hint_label.setWordWrap(True)
        display_layout.addWidget(hint_label)

        display_group.setLayout(display_layout)
        layout.addWidget(display_group)

        layout.addWidget(make_separator())

        # Shortcut Settings
        shortcut_group = QGroupBox("Keyboard Shortcut")
        shortcut_layout = QVBoxLayout()

        shortcut_row = QHBoxLayout()
        shortcut_label = QLabel("Open Tag Audit:")
        shortcut_label.setMinimumWidth(100)

        self.shortcut_edit = QKeySequenceEdit()
        self.shortcut_edit.setKeySequence(QKeySequence(self.shortcut))
        # Only keep a single key combo (Qt 6.5+), not a multi-step chord
        if hasattr(self.shortcut_edit, "setMaximumSequenceLength"):
            self.shortcut_edit.setMaximumSequenceLength(1)

        clear_button = QPushButton("Clear")
        clear_button.clicked.connect(self.shortcut_edit.clear)

        reset_button = QPushButton("Reset")
        reset_button.clicked.connect(self.reset_shortcut)

        shortcut_row.addWidget(shortcut_label)
        shortcut_row.addWidget(self.shortcut_edit)
        shortcut_row.addWidget(clear_button)
        shortcut_row.addWidget(reset_button)
        shortcut_layout.addLayout(shortcut_row)

        shortcut_hint = QLabel(
            f"<i>Click the box and press the key combination you want. "
            f"Clear leaves it without a shortcut. Reset restores "
            f"{DEFAULT_SHORTCUT}.</i>"
        )
        shortcut_hint.setWordWrap(True)
        shortcut_layout.addWidget(shortcut_hint)

        shortcut_group.setLayout(shortcut_layout)
        layout.addWidget(shortcut_group)

        layout.addStretch()

        # Buttons
        button_layout = QHBoxLayout()
        save_button = QPushButton("Save")
        save_button.clicked.connect(self.save_config)
        cancel_button = QPushButton("Cancel")
        cancel_button.clicked.connect(self.reject)

        button_layout.addStretch()
        button_layout.addWidget(save_button)
        button_layout.addWidget(cancel_button)

        layout.addLayout(button_layout)
        self.setLayout(layout)

    def reset_shortcut(self):
        self.shortcut_edit.setKeySequence(QKeySequence(DEFAULT_SHORTCUT))

    def save_config(self):
        """Save configuration"""
        config = mw.addonManager.getConfig(ADDON_NAME) or {}
        config["abbreviate_tags"] = self.abbreviate_checkbox.isChecked()
        config["shortcut"] = self.shortcut_edit.keySequence().toString()

        mw.addonManager.writeConfig(ADDON_NAME, config)

        # Push the new shortcut to any browser windows that are already open
        from . import tag_audit
        tag_audit.refresh_shortcuts()

        tooltip("Configuration saved!")
        self.accept()

def show_config_dialog(parent=None):
    """Show the configuration dialog"""
    dialog = TagAuditConfigDialog(parent or mw)
    dialog.exec()
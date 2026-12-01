# SPDX-License-Identifier: GPL-2.0-or-later
# Copyright (C)  2026  Jordan Bussanich

# SQLite Search UI
# Hacked together by Jordan Bussanich

import tkinter as tk

from .controller import SettingsController
from .view import SettingsView

from ..window_manager import AbstractWindow

class SettingsWindow(AbstractWindow):
    def __init__(self, parent: tk.Tk, version: str) -> None:
        self.parent = parent
        self.window = tk.Toplevel(parent)

        view = SettingsView(self.window)
        controller = SettingsController()
        
        super().__init__(view, controller, version)

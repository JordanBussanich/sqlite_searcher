# SPDX-License-Identifier: GPL-2.0-or-later
# Copyright (C)  2026  Jordan Bussanich

# SQLite Search UI
# Hacked together by Jordan Bussanich

from typing import TYPE_CHECKING

from ..window_manager import AbstractView

if TYPE_CHECKING:
    from .controller import SettingsController


class SettingsView:
    def controller(self) -> SettingsController:
        return self._controller

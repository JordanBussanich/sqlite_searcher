# SPDX-License-Identifier: GPL-2.0-or-later
# Copyright (C)  2026  Jordan Bussanich

# SQLite Search UI
# Hacked together by Jordan Bussanich

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .view import SettingsView


class SettingsController:
    @property
    def view(self) -> SettingsView:
        return self._view


    def __init__(self) -> None:
        pass

# --------------------------------------------------
# -*- Python -*- Compatibility Header
#
# Copyright (C) 2023 Developer Jarvis (Pen Name)
#
# This file is part of the Distributed KV Store with Replication Library. This library is free
# software; you can redistribute it and/or modify it under the
# terms of the GNU General Public License as published by the
# Free Software Foundation; either version 3, or (at your option)
# any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program. If not, see <https://www.gnu.org/licenses/>.
#
# SPDX-License-Identifier: GPL-3.0-or-later
#
# Distributed KV Store with Replication - Multiple nodes storing data with leader election
#                   Skills: networking, distributed algorithms (Raft-lite) concurrency
#
# Author: Developer Jarvis (Pen Name)
# Contact: https://github.com/DeveloperJarvis
#
# --------------------------------------------------

# --------------------------------------------------
# test_utils MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import os
import pytest
from pathlib import Path
from distributed_kv_store.utils import ensure_dir, require_root


def test_ensure_dir_creates_directory(tmp_path):
    # path = os.path.join(tmp_path, "data")
    path = tmp_path / "data"
    ensure_dir(path)
    assert path.exists()
    assert path.is_dir()


def test_require_root_raises_when_not_root(monkeypatch):
    monkeypatch.setattr(os, "geteuid", lambda: 1000)
    with pytest.raises(PermissionError):
        require_root()


def test_require_root_passes_when_root(monkeypatch):
    monkeypatch.setattr(os, "geteuid", lambda: 0)
    require_root()  # should not raise

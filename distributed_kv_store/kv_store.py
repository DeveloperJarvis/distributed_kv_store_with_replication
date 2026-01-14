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
# kv_store MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
from threading import RLock
from .utils import synchronized


# --------------------------------------------------
# kvstore
# --------------------------------------------------
class KVStore:
    """Simple thread-safe key-value store."""
    def __init__(self):
        self.store = {}
        self.lock = RLock()
    
    @synchronized(lock=lambda self: self.lock)
    def get(self, key: str):
        return self.store.get(key)
    
    @synchronized(lock=lambda self: self.lock)
    def set(self, key: str, value):
        self.store[key] = value
    
    @synchronized(lock=lambda self: self.lock)
    def delete(self, key: str):
        self.store.pop(key, None)

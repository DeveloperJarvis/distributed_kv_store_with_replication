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
# __init__ MODULE
# --------------------------------------------------
"""
Distributed KV Store with Replication

A minimal distributed  key-value store supporting replication and leader election.

Modules:
- node: Node representation
- runtime: Entry point for running a node
- kv_store: Core key-value storage
- replication: Replication logic for consistency
- leader_election: Leader election and Raft-lite algorithm
- networking: Communication between nodes
- utils: Helper functions
- loggerL Logging setup
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
from .node import Node
from .runtime import main
from .kv_store import KVStore
from .replication import Replicator
from .leader_election import LeaderElection
from .networking import Network
from .utils import ensure_dir, require_root
from .logger import setup_logger

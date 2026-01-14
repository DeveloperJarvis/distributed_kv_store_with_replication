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
# config MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import os


# --------------------------------------------------
# config
# --------------------------------------------------
class Config:
    """
    Central configuration for the Distibuted KV Store.
    """

    # Networking
    DEFAULT_NODE_PORT = int(os.getenv("KV_NODE_PORT", "5000"))
    DEFAULT_CLUSTER_NODES = os.getenv("KV_CLUSTER_NODES", "localhost:5000").split(",")

    # KV Store
    DEFAULT_DATA_DIR = os.getenv("KV_DATA_DIR", "/var/lib/dkv")
    LOG_LEVEL = os.getenv("KV_LOG_LEVEL", "INFO")

    # Leader Election
    ELECTION_TIMEOUT_SEC = int(os.getenv("KV_ELECTION_TIMEOUT", "5"))
    HEARTBEAT_INTERVAL_SEC = int(os.getenv("KV_HEARTBEAT_INTERVAL", "2"))

    # Logging
    PROJECT_DIR = os.path.abspath(os.path.join(
        os.path.dirname(__file__), ".."
    ))
    LOG_FILE = os.path.join(PROJECT_DIR, "logs",
                            "kv_store.log")
    
    # Replication
    REPLICATION_FACTOR = int(os.getenv("KV_REPLICATION_FACTOR", "3"))

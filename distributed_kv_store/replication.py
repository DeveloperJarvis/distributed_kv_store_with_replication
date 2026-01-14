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
# replication MODULE
# --------------------------------------------------
"""
simple follower replication.
"""
# --------------------------------------------------
# imports
# --------------------------------------------------


# --------------------------------------------------
# replicator
# --------------------------------------------------
class Replicator:
    """Replicates KV operations to follower nodes."""
    def __init__(self, node):
        self.node = node
    
    def replicate_set(self, key, value):
        """Send set operation to all followers."""
        for follower in self.node.followers:
            self.node.network.send(
                follower,
                {
                    "op": "set",
                    "key": key,
                    "value": value,
                }
            )
    
    def replicate_delete(self, key):
        """Send delete operation to all followers."""
        for follower in self.node.followers:
            self.node.network.send(
                follower,
                {
                    "op": "delete",
                    "key": key,
                }
            )

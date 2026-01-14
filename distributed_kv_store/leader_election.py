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
# leader_election MODULE
# --------------------------------------------------
"""
Leader election using Raft-lite style heartbeat.
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
import threading
import time
import random


# --------------------------------------------------
# leader election
# --------------------------------------------------
class LeaderElection:
    def __init__(self, node):
        self.node = node
        self.leader_id = None
        self.last_heartbeat = time.time()
        self.election_timeout = random.uniform(3, 5)
        self.heartbeat_interval = 1
        self.running = False
    
    def start(self):
        """Start leader election and heartbeat loop."""
        self.running = True
        t = threading.Thread(target=self._election_loop,
                             daemon=True)
        t.start()
    
    def _election_loop(self):
        """Main loop for leader election."""
        while self.running:
            now = time.time()

            if self.node.is_leader:
                self.send_heartbeat()
                time.sleep(self.heartbeat_interval)
            else:
                if (now - self.last_heartbeat 
                    > self.election_timeout):
                    self.start_election()
                time.sleep(0.5)
    
    def start_election(self):
        """
        Randomized simple election: first node becomes leader.
        """
        # if self.leader_id is None:
        self.leader_id = self.node.node_id
        self.node.is_leader = True
    
    def send_heartbeat(self):
        """Send heartbeat to all followers."""
        for follower in self.node.followers:
            self.node.network.send(
                follower,
                {
                    "op": "heartbeat",
                    "leader": self.node.node_id
                }
            )
    
    def on_heartbeat(self, leader_id):
        self.leader_id = leader_id
        self.last_heartbeat = time.time()
        self.node.is_leader = False

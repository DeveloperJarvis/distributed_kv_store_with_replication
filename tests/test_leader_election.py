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
# test_leader_election MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import time
from distributed_kv_store.leader_election import LeaderElection


# --------------------------------------------------
# fake network
# --------------------------------------------------
class FakeNetwork:
    def __init__(self):
        self.sent = []
    
    def send(self, target, message):
        self.sent.append((target, message))


# --------------------------------------------------
# fake node
# --------------------------------------------------
class FakeNode:
    def __init__(self):
        self.node_id = "node1"
        self.is_leader = False
        self.followers = [("127.0.0.1", 5001)]
        self.network = FakeNetwork()


def test_start_election_sets_leader():
    node = FakeNode()
    election = LeaderElection(node)

    election.start_election()

    assert node.is_leader is True
    assert election.leader_id == "node1"


def test_heartbeat_sent_when_leader():
    node = FakeNode()
    election = LeaderElection(node)

    node.is_leader = True
    election.send_heartbeat()

    assert len(node.network.sent) == 1
    target, msg = node.network.sent[0]
    assert msg["op"] == "heartbeat"
    assert msg["leader"] == "node1"

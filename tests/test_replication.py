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
# test_replication MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
from distributed_kv_store.replication import Replicator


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
        self.followers = [("127.0.0.1", 5001), ("127.0.0.1", 5002)]
        self.network = FakeNetwork()


def test_replicate_set_sends_to_all_followers():
    node = FakeNode()
    repl = Replicator(node)

    repl.replicate_set("x", 10)

    assert len(node.network.sent) == 2
    for _, msg in node.network.sent:
        assert msg["op"] == "set"
        assert msg["key"] == "x"
        assert msg["value"] == 10


def test_replicate_delete_sends_to_all_followers():
    node = FakeNode()
    repl = Replicator(node)

    repl.replicate_delete("x")

    assert len(node.network.sent) == 2
    for _, msg in node.network.sent:
        assert msg["op"] == "delete"
        assert msg["key"] == "x"

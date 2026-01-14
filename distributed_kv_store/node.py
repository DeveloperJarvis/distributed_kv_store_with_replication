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
# node MODULE
# --------------------------------------------------
"""
Represents a single node in the distributed KV cluster.
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
from .kv_store import KVStore
from .replication import Replicator
from .leader_election import LeaderElection
from .networking import Network
from .logger import setup_logger


# --------------------------------------------------
# node
# --------------------------------------------------
class Node:
    def __init__(self, node_id: str, host: str, port: int,
                 peers=None):
        """
        Initialize a KV cluster node.
        : param node_id: Unique identifier for the node
        : param host: Network host
        : param port: Network port
        : param peers: Network peers
        """
        self.node_id = node_id
        self.host = host
        self.port = port
        self.is_leader = False
        self.kv_store = KVStore()
        self.network = Network(host, port)
        self.replicator = Replicator(self)
        self.leader_election = LeaderElection(self)
        self.followers = peers if peers else []
        self.logger = setup_logger(f"Node-{node_id}")

    def start(self):
        """
        Start the node services.
        """
        self.logger.info(
            f"Starting node {self.node_id} at {self.host}:{self.port}"
        )
        self.network.add_listener(self._handle_message)
        self.network.receive()
        self.leader_election.start()

    def stop(self):
        """
        Gracefully stop the node.
        """
        self.leader_election.running = False
        try:
            self.network.sock.close()
        except OSError:
            pass
        self.logger.info("Node shutdown complete")

    def _handle_message(self, msg, addr):
        op = msg.get("op")

        if op == "heartbeat":
            self.leader_election.leader_id = msg["leader"]
            self.is_leader = False
            self.logger.info(
                f"Received heartbeat from leader {msg['leader']}"
            )
        
        elif op == "set":
            key = msg.get("key")
            value = msg.get("value")
            self.kv_store.set(key, value)
            self.logger.info(
                f"SET key={key} value={value}"
            )

            if self.is_leader:
                self.replicator.replicate_set(key, value)
        
        elif op == "delete":
            key = msg.get("key")
            self.kv_store.delete(key)
            self.logger.info(
                f"DELETE key={key}"
            )

            if self.is_leader:
                self.replicator.replicate_delete(key)
        
        elif op == "get":
            key = msg.get("key")
            value = self.kv_store.get(key)
            reply_to = msg.get("reply_to")

            self.logger.info(
                f"GET key={key} value={value}"
            )

            if reply_to and reply_to[1] != 0:
                self.network.send(tuple(reply_to), {
                    "op": "get_response",
                    "key": key,
                    "value": value,
                })
        
        else:
            self.logger.warning(
                f"Unknown operation received: {msg}"
            )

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
# networking MODULE
# --------------------------------------------------
"""
minimal communication between nodes.
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
import socket
import threading
import json


# --------------------------------------------------
# network
# --------------------------------------------------
class Network:
    """Network abstraction for node-to-node communication."""
    def __init__(self, host: str, port: int):
        self.host = host
        self.port = port
        self.sock = socket.socket(
            socket.AF_INET, socket.SOCK_DGRAM
        )
        self.sock.bind((self.host, self.port))
        self.listeners = []
    
    def send(self, target: tuple, message: dict):
        """Send a JSON message to another node (UDP)."""
        data = json.dumps(message).encode("utf-8")
        self.sock.sendto(data, target)
    
    def receive(self):
        """Start receiving messages."""
        def listener():
            while True:
                data, addr = self.sock.recvfrom(4096)
                msg = json.loads(data.decode("utf-8"))
                for callback in self.listeners:
                    callback(msg, addr)
        t = threading.Thread(target=listener, daemon=True)
        t.start()
    
    def add_listener(self, callback):
        """Register a callback for incoming messages."""
        self.listeners.append(callback)

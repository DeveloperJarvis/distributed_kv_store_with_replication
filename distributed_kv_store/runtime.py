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
# runtime MODULE
# --------------------------------------------------
"""
CLI entry point for running a node.
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
import argparse
import time
from .node import Node


def main():
    parser = argparse.ArgumentParser(
        description="Distributed KV Store Node"
    )
    parser.add_argument(
        "--id", required=True, help="Node ID"
    )
    parser.add_argument(
        "--host", default="127.0.0.1", help="Host address"
    )
    parser.add_argument(
        "--port", type=int, default=5000, help="Port number"
    )
    parser.add_argument(
        "--peers", nargs="*",
        help="List of peer addresses host:port"
    )
    args = parser.parse_args()

    peers = ([tuple(p.split(":")) for p in args.peers] 
             if args.peers else [])
    peers = [(host, int(port)) for host, port in peers]

    node = Node(args.id, args.host, args.port, peers)
    node.start()
    print(
        f"Node {args.id} running at {args.host}:{args.port}"
        f" with peers {peers}"
    )
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nShutting down node...")
        node.stop()
        print("Node stopped cleanly.")

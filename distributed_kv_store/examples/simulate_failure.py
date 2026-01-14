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
# simulate_failure MODULE
# --------------------------------------------------
"""
Example: Simulare leader failure and observe re-election

Steps:
1. Start 3 nodes:
    - Node A (leader)
    - Node B (follower)
    - Node C (follower)
2. Kill Node A
3. Observe logs of Node B or C becoming leader
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
import os
import signal
import subprocess
import sys
import time
from config.config import Config


# KV_NODE_CMD = os.path.join(sys.prefix, "bin", "kv_node")


def start_node(node_id, port, peers):
    """
    Start a node subprocess with given peers.
    Returns the Popen object.
    """
    cmd = [
        "python3", "-m", "distributed_kv_store.runtime",
        # KV_NODE_CMD,
        "--id", node_id,
        "--port", str(port),
        "--peers", *peers,
    ]
    return subprocess.Popen(cmd)


def stop_node(proc, name):
    """Gracefully stop a node process."""
    if proc.poll() is None: # if still running
        proc.send_signal(signal.SIGINT)
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.terminate()
            proc.wait()
    print(f"{name} stopped.")


def main():
    print("Starting 3-node cluster...")

    node1 = start_node("node1", 5000,
                       ["127.0.0.1:5001", "127.0.0.1:5002"])
    node2 = start_node("node2", 5001,
                       ["127.0.0.1:5000", "127.0.0.1:5002"])
    node3 = start_node("node3", 5002,
                       ["127.0.0.1:5000", "127.0.0.1:5001"])
    
    # time.sleep(6)

    # print("\nSimulating leader failure (killing node1)...")
    # os.kill(node1.pid, signal.SIGTERM)

    # print("Waiting for re-election...")
    # time.sleep(10)

    # print("\nSimulation complete.")
    # print("Check logs to see with node became leader.")

    # node2.terminate()
    # node3.terminate()

    try:
        print("Waiting for initial leader election...")
        time.sleep(6)

        print("\nSimulating leader failure (killing node1)...")
        stop_node(node1, "node1")

        print("Waiting for re-election...")
        time.sleep(10)
    
    finally:
        print("\nStopping remaining nodes...")
        stop_node(node2, "node2")
        stop_node(node3, "node3")
    
    print(f"\nSimulation complete. Check {Config.LOG_FILE}"
          " to see which node become leader.")


if __name__ == "__main__":
    main()

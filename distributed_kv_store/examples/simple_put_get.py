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
# simple_put_get MODULE
# --------------------------------------------------
"""
Example: Simple PUT / GET interaction with the Distributed KV Store.

Assumes:
- A leader node is running at localhost:5000
- Followers (if any) are already started
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
import socket
import json
import time


LEADER_ADDR = ("127.0.0.1", 5000)


def send_message(message: dict, sock=None):
    sock = sock or socket.socket(
        socket.AF_INET, socket.SOCK_DGRAM
    )
    sock.sendto(json.dumps(message).encode("utf-8"),
                LEADER_ADDR)
    return sock


def main():
    print("Sending SET request to leader...")
    # ---- SET ----
    send_message({
        "op": "set",
        "key": "language",
        "value": "python",
    })

    time.sleep(1)
    
    print("Sending GET request to leader...")
    # ---- GET with reply ----
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    sock.bind(("127.0.0.1", 0))

    send_message({
        "op": "get",
        "key": "language",
        "reply_to": sock.getsockname(),
    }, sock)

    print("Done. Check leader logs for output.")

    data, _ = sock.recvfrom(4096)
    print("Response: ", json.loads(data.decode()))

    sock.close()


if __name__ == "__main__":
    main()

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
# logger MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import logging
import os
from config.config import Config


def setup_logger(name: str):
    """Setup a logger with file output."""
    os.makedirs(os.path.dirname(Config.LOG_FILE),
                exist_ok=True)
    
    logger = logging.getLogger(name)
    if not logger.handlers:
        logging.basicConfig(
            level=logging.INFO,
            filename=Config.LOG_FILE,
            format="[%(asctime)s] [%(levelname)s] %(name)s: %(message)s",
        )
    return logger

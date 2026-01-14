# Distributed KV Store with Replication

**A minimal distributed key-value store with replication and leader election (Raft-lite).**

---

## **Table of Contents**

- [Overview](#overview)
- [Features](#features)
- [Architecture](#architecture)
- [Requirements](#requirements)
- [Installation](#installation)
- [Usage](#usage)
- [Testing](#testing)
- [Contributing](#contributing)
- [License](#license)

---

## 🏃🏻‍♂️ How to run

```bash
# setup environment
python3 -m venv .env

# activate env
source .env/bin/activate

# setup
pip install -e .

# Run node
kv_node --id node1 --port 5000

# Run client
sudo python3 examples/simple_put_get.py
```

---

## **Overview**

This project implements a **distributed key-value store** that supports:

- Multiple nodes storing data with replication.
- Leader election using a **Raft-lite algorithm**.
- Concurrency-safe read/write operations.
- Basic fault tolerance against node failures.

It is implemented in **Python**, focusing on **networking, distributed algorithms, and concurrency**.

---

## **Features**

- **Leader Election:** Ensures a single leader manages writes.
- **Replication:** Leader replicates updates to followers to maintain consistency.
- **Client Requests:** Supports `GET` and `PUT` operations.
- **Concurrency:** Safe handling of multiple simultaneous client requests.
- **Fault Tolerance:** Handles leader or follower failures gracefully.
- **Extensible:** Designed for easy enhancements like sharding and snapshots.

---

## **Architecture**

- **Node:** Each node maintains a local KV store, role (leader/follower), term, and log.
- **Leader Election Module:** Elects a leader via Raft-lite when needed.
- **Replication Module:** Leader propagates writes to followers and ensures majority commits.
- **Networking Layer:** Nodes communicate over TCP/HTTP using RPC messages.
- **Concurrency:** Separate threads or async coroutines handle client requests, RPCs, and timers.

**Workflow Overview:**

1. Leader handles all `PUT` requests.
2. Leader sends replication messages to followers.
3. Followers acknowledge entries; leader commits after majority.
4. `GET` requests can be served by any node (depending on consistency level).
5. Leader heartbeat prevents unnecessary elections; followers detect leader failure via timeout.

---

## **Requirements**

- **Python >= 3.9**
- Standard libraries: `threading`, `asyncio`, `socket`, `json`, `logging`
- Optional: `pytest` for testing

---

## **Installation**

Clone the repository:

```bash
git clone https://github.com/DeveloperJarvis/distributed-kv-store.git
cd distributed-kv-store
```

(Optional) Create a virtual environment:

```bash
python3 -m venv .env
source .env/bin/activate
```

Install development dependencies:

```bash
pip install -r requirements.txt
```

---

## **Usage**

Start nodes:

```bash
python node.py --id 1 --port 5000
python node.py --id 2 --port 5001
python node.py --id 3 --port 5002
```

Perform operations:

```bash
# Put a key-value pair
curl -X PUT http://localhost:5000/key -d '{"value": "hello"}'

# Get a key
curl http://localhost:5000/key
```

Leader election occurs automatically if the current leader fails.

---

## **Testing**

Run unit tests using `pytest`:

```bash
pytest tests/
```

Tests cover:

- Leader election
- Replication correctness
- Concurrency handling
- KV store operations

---

## **Contributing**

Contributions are welcome!

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/my-feature`)
3. Commit changes (`git commit -m "Add feature"`)
4. Push (`git push origin feature/my-feature`)
5. Open a Pull Request

---

## **License**

This project is licensed under **GPL-3.0-or-later**.

For details, see [LICENSE](https://www.gnu.org/licenses/gpl-3.0.html).

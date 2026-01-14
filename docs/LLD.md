# **Low-Level Design (LLD) – Distributed KV Store with Replication**

## **1. Requirements**

### **Functional Requirements**

1. Store key-value pairs across multiple nodes.
2. Support **leader election** (Raft-lite style) for consistency.
3. Replicate data from leader to followers.
4. Read/Write operations:

   - `PUT key value` → Leader writes, replicates to followers.
   - `GET key` → Can be served by any node (optional: read from leader for strong consistency).

5. Handle **node failures** gracefully.
6. Support eventual consistency with simple quorum if desired.

### **Non-Functional Requirements**

1. Scalable: Adding new nodes without downtime.
2. High availability: tolerate node failures.
3. Concurrency safe for multiple clients.
4. Network partition tolerant (basic).

---

## **2. System Components**

### **A. Node**

- Each node runs a **KV store instance**.
- Maintains:

  - `data_store`: In-memory dictionary for key-value pairs.
  - `node_id`: Unique identifier.
  - `role`: `Leader` or `Follower`.
  - `term`: Logical clock for leader election.
  - `log`: Optional list of operations (for Raft-lite replication).

- Handles RPC calls from other nodes and clients.

---

### **B. Leader Election Module**

- Responsible for electing a leader among nodes.
- Raft-lite approach:

  - Each node maintains a **term**.
  - Follower nodes timeout → start election.
  - Candidates request votes from other nodes.
  - Node with majority votes becomes **Leader**.

- Leader sends **heartbeats** periodically to prevent new elections.

---

### **C. Replication Module**

- When leader receives a `PUT` request:

  - Logs the request locally.
  - Sends `AppendEntries` RPCs to all followers.
  - Waits for **majority acknowledgment**.
  - Marks entry as committed and applies to in-memory store.

- Followers:

  - Receive `AppendEntries` from leader.
  - Apply changes in order to local `data_store`.

---

### **D. Client Request Handler**

- Accepts requests from external clients:

  - `GET key`
  - `PUT key value`

- Routes requests:

  - Writes (`PUT`) must go to **Leader**.
  - Reads (`GET`) can be served locally or from leader depending on consistency.

---

### **E. Networking Layer**

- Nodes communicate over **TCP or UDP sockets** or **HTTP/REST**.
- RPC messages include:

  - `RequestVote(term, candidate_id)`
  - `AppendEntries(term, leader_id, entries)`
  - `Heartbeat(term, leader_id)`

- Handles message serialization (JSON, protobuf) and deserialization.

---

### **F. Concurrency / Threading**

- **Asynchronous message handling**:

  - Separate threads for:

    - Listening for client requests.
    - Listening for inter-node RPCs.
    - Leader heartbeats and election timers.

- Protect shared state (`data_store`, `log`, `term`, `role`) with **locks** (mutex) or use **asyncio queues**.

---

### **G. Persistence (Optional)**

- Logs and snapshots can be persisted to disk for recovery after node crash.
- Helps with:

  - Node restart
  - Leader crash and log catch-up

---

## **3. Data Structures**

| Component      | Data Structure                                      |
| -------------- | --------------------------------------------------- |
| KV Store       | `dict` for key-value                                |
| Log            | `list` of `(term, key, value)` tuples               |
| Node State     | `{ node_id, role, term, voted_for, data_store }`    |
| RPC Messages   | `dict` or JSON: `{type, term, key, value, entries}` |
| Election Timer | Timestamp / thread timer                            |

---

## **4. Workflows**

### **A. Leader Election**

1. Follower times out → becomes Candidate.
2. Candidate increases `term`, votes for self.
3. Sends `RequestVote` RPC to all other nodes.
4. If receives **majority votes**, becomes Leader.
5. Leader starts sending **heartbeat RPCs** to maintain authority.

---

### **B. Put Operation**

1. Client sends `PUT key value` to Leader.
2. Leader appends to local log.
3. Sends `AppendEntries` RPC to followers.
4. Waits for acknowledgments from **majority**.
5. Marks log entry as committed.
6. Updates in-memory `data_store`.

---

### **C. Get Operation**

1. Client sends `GET key`.
2. Node returns value:

   - Strong consistency: redirect to Leader.
   - Eventual consistency: return local value.

---

### **D. Node Failure & Recovery**

- Follower crash: Leader continues serving requests.
- Leader crash:

  1. Followers detect heartbeat timeout.
  2. New leader election triggered.

- Restarting node:

  - Fetch log entries from leader to sync state.

---

## **5. Concurrency Considerations**

- **Critical Sections:**

  - Modifying `data_store` → lock required.
  - Updating `term`, `role`, `log` → lock required.

- **Threading model:**

  - Async server (asyncio) or multi-threaded.
  - Each RPC handled in separate thread or coroutine.

- **Leader election timer** runs independently of request handling.

---

## **6. Node Interaction Diagram (Simplified)**

```
Client --> Node (Follower) --> Redirect to Leader
Client --> Node (Leader) --> AppendEntries --> Followers
Follower --> Leader: ACK
Leader: commit entry after majority ACK
```

---

## **7. Advantages / Features**

- Lightweight Raft-lite for simplicity.
- In-memory KV with optional persistence.
- Handles leader failures and network partitions.
- Concurrency safe with locks / async.

---

### **8. Optional Enhancements**

- Sharding keys across nodes.
- Snapshotting to reduce log size.
- Advanced consistency levels:

  - Read-from-leader → strong consistency
  - Read-from-any → eventual consistency

- Metrics/Monitoring via Prometheus.
- TLS for RPC security.

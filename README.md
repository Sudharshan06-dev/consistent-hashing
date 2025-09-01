# 🌀 Consistent Hashing Simulator

A Python-based simulator to learn, visualize, and understand how **Consistent Hashing** works under the hood — including virtual nodes, key reassignment on server addition/removal, and real-world trade-offs.

---

## 🧠 What is Consistent Hashing?

Consistent Hashing is a **partitioning technique** that distributes keys across nodes (e.g., servers, caches, database partitions) in a way that **minimizes key movement** when nodes are added or removed.

Unlike modulo-based distribution (`hash(key) % N`), consistent hashing ensures that:
- When a node is added/removed, **only a small subset of keys are remapped**
- The system remains **scalable, fault-tolerant, and balanced**

---

## 💡 Why Use This?

This simulator helps you:
- Build a hash ring with **real hashing (MD5)**
- Add and remove servers with **virtual nodes**
- Track **key-to-server mappings** dynamically
- Visualize server and key positions using **matplotlib**
- See **key movement** during rebalancing
- Understand the **truth behind "key goes to next clockwise server"**

---

## 🛠 How It Works (End-to-End Flow)

1. **Build the ring**  
   Add server nodes to the ring by hashing their ID (`ServerA`, `ServerB`, etc.) using MD5. If virtual nodes are used, each server is hashed multiple times with different suffixes (e.g., `ServerA#0`, `ServerA#1`).

2. **Add a key**  
   Each key (e.g., `User123`) is hashed and placed on the ring.  
   It is assigned to the **first server in the ring clockwise from its hash value** (not visually, but **numerically**).

3. **Visualize the ring**  
   Use matplotlib to see the full ring — servers in red, keys in blue. You can see how keys distribute across servers.

4. **Remove a server**  
   When a server (and its virtual nodes) is removed, **only the keys that fell into its ranges are reassigned** to the next available nodes.

5. **See minimal key movement**  
   Consistent hashing ensures that **most keys remain with their original servers**, even during topology changes.

---

## ⚠️ Important Clarification: The Visual Ring ≠ Actual Mapping

YouTube videos often say:
> "Keys between Server A and Server B go to Server B."

This is **true** — but **only numerically**, not visually.

✅ **Consistent hashing works by comparing numeric hash values**, not by measuring distances on a circle.  
So a key that "looks close" to ServerA on a diagram might still be routed to ServerB — **because its hash value falls within ServerB's numeric range**.

🧪 To verify this, always log:
- `hash(key)`
- `hash(server virtual nodes)`
- Sorted hash ring
- Output of `bisect_right` or equivalent

---

## 📦 Project Structure

consistent_hashing/
├── ring.py               # Core logic (ring, hash mapping, rebalancing)
├── visualizer.py         # Matplotlib-based ring plot
├── main.py               # Sample script to run scenarios
├── README.md             # You’re here!

---

## 🚀 Getting Started

### 1. Install dependencies

```bash
pip install matplotlib

2. Run the simulation

python main.py

3. Sample Output
	•	Before removing ServerB: keys are distributed across A, B, C
	•	After removing ServerB: only a few keys are reassigned to A/C

🧪 Features Implemented
	•	✅ True consistent hashing ring with 128-bit MD5 hashing
	•	✅ Virtual nodes for better load balancing
	•	✅ Key-to-server and server-to-key mappings
	•	✅ Key reassignments on server removal
	•	✅ Accurate ring visualization with matplotlib
	•	✅ Precise hash range calculation, not just visual proximity

🌐 Real-World Inspirations

This project simulates the core consistent hashing behavior used in:
	•	🔸 Amazon DynamoDB (partition mapping, replication)
	•	🔸 Cassandra (token ring)
	•	🔸 Redis Cluster (slot-based hashing)
	•	🔸 CDNs (edge server mapping)
	•	🔸 Distributed caches (Memcached, Hazelcast)

⸻

🌟 Possible Extensions
	•	Key replication (to next r servers)
	•	Fault tolerance simulation (server down, read from replicas)
	•	Animated ring transitions (matplotlib or Plotly)
	•	Flask-based interactive UI
	•	CSV export for key mappings

👨‍💻 Author & Acknowledgments

Built with ❤️ for deep system design learning.
Inspired by ByteByteGo visuals, DynamoDB docs, and real production systems.
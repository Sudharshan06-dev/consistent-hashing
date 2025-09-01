from ring import ConsistentHashRing
from visualizer import draw_ring

# Sample user keys
keys = ["UserA", "UserB", "UserC", "UserD", "UserE"]

# Create ring with virtual nodes (optional, but good for real-world sim)
ring = ConsistentHashRing(virtual_nodes=3)

# Add initial servers
ring.add_server("ServerA")
ring.add_server("ServerB")
ring.add_server("ServerC")

# Add user keys
for key in keys:
    ring.add_key(key)

print("\n--- Initial Key to Server Mapping ---")
for key in keys:
    print(f"{key} → {ring.keys_to_server[key]}")

# Optional: Visualize the ring before removal
key_hashes = {key: ring._hash(key) for key in keys}
draw_ring(ring.ring, ring.nodes, key_hashes, title="Before Removing ServerB")

# Remove one server and trigger key rebalance
ring.remove_server_and_reassign_keys("ServerB")

print("\n--- After Removing ServerB ---")
for key in keys:
    print(f"{key} → {ring.keys_to_server[key]}")

# Optional: Visualize the ring after removal
draw_ring(ring.ring, ring.nodes, key_hashes, title="After Removing ServerB")
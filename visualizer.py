import matplotlib.pyplot as plt
import math

MAX_HASH = 2**128

def hash_to_angle(h):
    return (h % MAX_HASH) / MAX_HASH * 2 * math.pi

def draw_ring(ring_hashes, node_mapping, key_hashes=None, title="Consistent Hash Ring"):
    fig, ax = plt.subplots(figsize=(8, 8))
    radius = 3.0

    # Draw outer circle
    circle = plt.Circle((0, 0), radius, color='lightgray', fill=False, linewidth=2)
    ax.add_artist(circle)

    # Plot server nodes
    for h in ring_hashes:
        angle = hash_to_angle(h)
        x = radius * math.cos(angle)
        y = radius * math.sin(angle)
        server_id = node_mapping[h]
        ax.plot(x, y, 'ro')  # red dot
        ax.text(x + 0.1, y + 0.1, server_id, fontsize=9)

    # Plot keys
    if key_hashes:
        for key, h in key_hashes.items():
            angle = hash_to_angle(h)
            x = (radius - 0.5) * math.cos(angle)
            y = (radius - 0.5) * math.sin(angle)
            ax.plot(x, y, 'bo')  # blue dot
            ax.text(x + 0.1, y + 0.1, key, fontsize=9, color='blue')

    ax.set_xlim(-radius - 1, radius + 1)
    ax.set_ylim(-radius - 1, radius + 1)
    ax.set_aspect('equal')
    ax.set_title(title)
    plt.axis('off')
    plt.show()
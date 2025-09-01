from bisect import bisect_right
import hashlib

class ConsistentHashRing:
    def __init__(self, virtual_nodes=0):
        self.ring = [] #To store all the server nodes in the ring
        self.nodes = dict() #To know at which hash which server id is present
        self.virtual_nodes = virtual_nodes #To know how many virtual nodes are present there
        self.server_to_keys = {} #To map all the keys a server has
        self.keys_to_server = {} #To map the key with its server id

    def _hash(self, key: str) -> int:
        return int(hashlib.md5(key.encode()).hexdigest(), 16) #Hash the incoming key and add it in our ring

    def add_server(self, server_id: str):

        #Loop through all the virtual nodes/servers that we have 
        #Hash the server id
        #Store the hash in the ring
        #Store at which hash which server is present
        #Sort the ring, so we can get the correct server id in O(log N)

        for i in range(self.virtual_nodes + 1):
            virtual_key = f"{server_id}#{i}"
            hash_val = self._hash(virtual_key)
            self.ring.append(hash_val)
            self.nodes[hash_val] = server_id

        self.ring.sort()
    
    def add_key(self, key):

        server_id = self.get_server_for_key(key)

        # Remove from old server if it existed
        old_server = self.keys_to_server.get(key)
        
        if old_server and key in self.server_to_keys.get(old_server, []):
            self.server_to_keys[old_server].remove(key)

        # Assign to new server
        self.server_to_keys.setdefault(server_id, []).append(key)
        self.keys_to_server[key] = server_id

    def get_server_for_key(self, key: str) -> str:
        #Hash the key that we get
        #Get the server present to its right, typically any server present to the right of the key will hold its value
        #Return the server id to the routing logic so it can send the data to the correct data node

        key_hash = self._hash(key)
        idx = bisect_right(self.ring, key_hash)
        if idx == len(self.ring):
            idx = 0
        return self.nodes[self.ring[idx]]

    def remove_server_and_reassign_keys(self, server_id: str):
        if server_id not in self.server_to_keys:
            print(f"No keys to reassign for server {server_id}.")
            return

        keys_to_move = self.server_to_keys.get(server_id, [])
        hash_to_remove = []

        # Identify all hash positions to remove
        for h, s_id in list(self.nodes.items()):
            if s_id == server_id:
                hash_to_remove.append(h)

        # Remove from ring and nodes
        for h in hash_to_remove:
            self.ring.remove(h)
            del self.nodes[h]

        # Remove old key-to-server mappings safely
        for key in keys_to_move:
            self.keys_to_server.pop(key, None)

        # Remove server's key mapping
        del self.server_to_keys[server_id]

        print(f"Removed server {server_id} from ring.")

        # Reassign all its keys to new servers
        for key in keys_to_move:
            self.add_key(key)

        print(f"Reassigned {len(keys_to_move)} keys.")


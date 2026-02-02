"""
Tree parsing and serialization functions.
"""


class GitTreeLeaf:
    """A leaf entry in a Git tree."""
    
    def __init__(self, mode, path, sha):
        self.mode = mode
        self.path = path
        self.sha = sha


def tree_parse_one(raw, start=0):
    """Parse one tree entry from raw data."""
    # Find the space terminator of the mode
    x = raw.find(b' ', start)
    assert (x - start == 5 or x - start == 6)

    # Read the mode
    mode = raw[start:x]

    # Find the NULL terminator of the path
    y = raw.find(b'\x00', x)
    # and read the path
    path = raw[x + 1:y]

    # Read the SHA and convert to an hex string
    sha = hex(
        int.from_bytes(
            raw[y + 1:y + 21], "big"))[2:]  # hex() adds 0x in front, we don't want that.
    
    return y + 21, GitTreeLeaf(mode, path, sha)


def tree_parse(raw):
    """Parse tree data into a list of GitTreeLeaf objects."""
    pos = 0
    max_len = len(raw)
    ret = list()
    while pos < max_len:
        pos, data = tree_parse_one(raw, pos)
        ret.append(data)

    return ret


def tree_serialize(obj):
    """Serialize a tree object back to raw format."""
    ret = b''
    for i in obj.items:
        ret += i.mode
        ret += b' '
        ret += i.path
        ret += b'\x00'
        sha = int(i.sha, 16)
        ret += sha.to_bytes(20, byteorder="big")
    return ret

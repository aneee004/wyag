"""
Git object classes: GitObject, GitBlob, GitCommit, GitTree, GitTreeLeaf.
"""

from .kvlm_parser import kvlm_parse, kvlm_serialize
from .tree_parser import tree_parse, tree_serialize


class GitObject:
    """Base class for Git objects."""

    repo = None

    def __init__(self, repo, data=None):
        self.repo = repo

        if data is not None:
            self.deserialize(data)

    def serialize(self):
        """This function MUST be implemented by subclasses.

        It must read the object's contents from self.data, a byte string, and do
        whatever it takes to convert it into a meaningful representation. What exactly
        that means depend on each subclass.
        """
        raise Exception("Unimplemented!")

    def deserialize(self, data):
        """Deserialize object data."""
        raise Exception("Unimplemented!")


class GitBlob(GitObject):
    """A Git blob object (file content)."""
    
    fmt = b'blob'

    def serialize(self):
        return self.blobdata

    def deserialize(self, data):
        self.blobdata = data


class GitCommit(GitObject):
    """A Git commit object."""
    
    fmt = b'commit'

    def deserialize(self, data):
        self.kvlm = kvlm_parse(data)

    def serialize(self):
        return kvlm_serialize(self.kvlm)


class GitTreeLeaf:
    """A leaf entry in a Git tree."""
    
    def __init__(self, mode, path, sha):
        self.mode = mode
        self.path = path
        self.sha = sha


class GitTree(GitObject):
    """A Git tree object (directory listing)."""
    
    fmt = b'tree'

    def deserialize(self, data):
        self.items = tree_parse(data)

    def serialize(self):
        return tree_serialize(self)


class GitTag(GitObject):
    """A Git tag object."""
    
    fmt = b'tag'

    def deserialize(self, data):
        self.kvlm = kvlm_parse(data)

    def serialize(self):
        return kvlm_serialize(self.kvlm)

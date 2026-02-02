"""
Command implementations for wyag CLI.
"""

import os
import sys

from .object_ops import object_find, object_hash, object_read, object_write
from .repository import GitRepository, repo_create, repo_find


def cmd_init(args):
    """Initialize a new Git repository."""
    repo_create(args.path)


def cmd_cat_file(args):
    """Display the content of a repository object."""
    repo = repo_find()
    cat_file(repo, args.object, fmt=args.type.encode())


def cat_file(repo, obj, fmt=None):
    """Helper function to display object content."""
    obj = object_read(repo, object_find(repo, obj, fmt=fmt))
    sys.stdout.buffer.write(obj.serialize())


def cmd_hash_object(args):
    """Compute object ID and optionally create a blob from a file."""
    if args.write:
        repo = GitRepository(".")
    else:
        repo = None

    with open(args.path, "rb") as fd:
        sha = object_hash(fd, args.type.encode(), repo)
        print(sha)


def cmd_log(args):
    """Display history of a given commit."""
    repo = repo_find()

    print("digraph wyaglog{")
    log_graphviz(repo, object_find(repo, args.commit), set())
    print("}")


def log_graphviz(repo, sha, seen):
    """Helper function to generate graphviz output for log."""
    if sha in seen:
        return
    seen.add(sha)

    commit = object_read(repo, sha)
    assert (commit.fmt == b'commit')

    if b'parent' not in commit.kvlm.keys():
        # Base case: the initial commit.
        return

    parents = commit.kvlm[b'parent']

    if type(parents) != list:
        parents = [parents]

    for p in parents:
        p = p.decode("ascii")
        print("c_{0} -> c_{1};".format(sha, p))
        log_graphviz(repo, p, seen)


def cmd_ls_tree(args):
    """Pretty-print a tree object."""
    repo = repo_find()
    obj = object_read(repo, object_find(repo, args.object, fmt=b'tree'))

    for item in obj.items:
        print("{0} {1} {2}\t{3}".format(
            "0" * (6 - len(item.mode)) + item.mode.decode("ascii"),
            # Git's ls-tree displays the type of the object pointed to.
            # We can do that too :)
            object_read(repo, item.sha).fmt.decode("ascii"),
            item.sha,
            item.path.decode("ascii")))


def cmd_checkout(args):
    """Checkout a commit inside of a directory."""
    repo = repo_find()

    obj = object_read(repo, object_find(repo, args.commit))

    # If the object is a commit, we grab its tree
    if obj.fmt == b'commit':
        obj = object_read(repo, obj.kvlm[b'tree'].decode("ascii"))

    # Verify that path is an empty directory
    if os.path.exists(args.path):
        if not os.path.isdir(args.path):
            raise Exception("Not a directory {0}!".format(args.path))
        if os.listdir(args.path):
            raise Exception("Not empty {0}!".format(args.path))
    else:
        os.makedirs(args.path)

    tree_checkout(repo, obj, os.path.realpath(args.path).encode())


def tree_checkout(repo, tree, path):
    """Helper function to recursively checkout a tree."""
    for item in tree.items:
        obj = object_read(repo, item.sha)
        dest = os.path.join(path, item.path)

        if obj.fmt == b'tree':
            os.mkdir(dest)
            tree_checkout(repo, obj, dest)
        elif obj.fmt == b'blob':
            with open(dest, 'wb') as f:
                f.write(obj.blobdata)


# Placeholder functions for commands mentioned in main() but not implemented
def cmd_add(args):
    raise NotImplementedError("add command not yet implemented")


def cmd_commit(args):
    raise NotImplementedError("commit command not yet implemented")


def cmd_ls_files(args):
    raise NotImplementedError("ls-files command not yet implemented")


def cmd_merge(args):
    raise NotImplementedError("merge command not yet implemented")


def cmd_rebase(args):
    raise NotImplementedError("rebase command not yet implemented")


def cmd_rev_parse(args):
    raise NotImplementedError("rev-parse command not yet implemented")


def cmd_rm(args):
    raise NotImplementedError("rm command not yet implemented")


def cmd_show_ref(args):
    raise NotImplementedError("show-ref command not yet implemented")


def cmd_tag(args):
    raise NotImplementedError("tag command not yet implemented")

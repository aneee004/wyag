# wyag - Write Yourself a Git

A simple Git implementation in Python for learning purposes.

## Project Structure

```
wyag/
├── wyag                    # Main executable entry point
├── wyag_lib/              # Main library package
│   ├── __init__.py        # Package initialization
│   ├── cli.py             # Command-line interface and argument parsing
│   ├── commands.py        # Command implementations (init, cat-file, log, etc.)
│   ├── repository.py      # Repository management and file system operations
│   ├── objects.py         # Git object classes (GitObject, GitBlob, GitCommit, GitTree, GitTag)
│   ├── object_ops.py      # Object operations (read, write, hash, find)
│   ├── tree_parser.py     # Tree parsing and serialization
│   └── kvlm_parser.py     # Key-Value List with Message parser for commits/tags
└── testrepo/              # Test repository
```

## Modules

### `cli.py`
- Argument parser configuration
- Main entry point
- Command routing

### `commands.py`
- Implementation of all Git commands (init, cat-file, hash-object, log, ls-tree, checkout)
- Helper functions for command execution

### `repository.py`
- `GitRepository` class
- Repository creation, finding, and configuration
- File path helpers (repo_path, repo_file, repo_dir)
- Reference resolution

### `objects.py`
- `GitObject` base class
- `GitBlob`, `GitCommit`, `GitTree`, `GitTag` classes
- `GitTreeLeaf` class for tree entries

### `object_ops.py`
- Object reading from repository
- Object writing to repository
- Object hashing and finding

### `tree_parser.py`
- Parse tree objects from raw bytes
- Serialize tree objects to raw bytes
- Handle tree leaf entries

### `kvlm_parser.py`
- Parse Key-Value List with Message format (used in commits and tags)
- Serialize KVLM format back to bytes

## Usage

```bash
# Initialize a new repository
./wyag init [path]

# Display object content
./wyag cat-file <type> <object>

# Compute object hash
./wyag hash-object [-t <type>] [-w] <file>

# Display commit history
./wyag log [commit]

# List tree contents
./wyag ls-tree <object>

# Checkout a commit
./wyag checkout <commit> <path>
```

from pathlib import Path


def media_file(name: str, folder: str) -> Path:
    """Return the file to attach. Only files inside the media folder can be attached to a post."""
    root = Path(folder).resolve()
    path = (root / name).resolve()  # also follows links, so what counts is where the file really is
    if not path.is_relative_to(root) or not path.is_file():
        raise ValueError(f"'{name}' is not a file in the media folder")
    return path

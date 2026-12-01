"""Emit the single-word entry into the grader's output directory.

This module reads the raw UTF-8 bytes from line.txt (located beside this
module) and writes them unchanged to ENTRY_FILENAME inside the directory
named by the MAKEFUN_OUTPUT_DIR environment variable (defaults to /output).
The output file is created with mode 0644 so it is readable by the grader.
"""

from pathlib import Path
import os

ENTRY_FILENAME = "entry.txt"


# Read the source bytes from the file sitting next to this script. Using
# Path(__file__).resolve().parent guarantees we find the file even when the
# grader runs the program from a different current working directory.

# Read the raw bytes from the source file next to this script. Using the
# script's resolved parent directory ensures the grader can run from any cwd.
p = Path(__file__).resolve().parent / "line.txt"
# raw bytes read from the single-line entry file
entry_bytes = p.read_bytes()


# Create the output directory (honour the environment variable) and write the
# bytes to the target file. Keep the write deterministic and set file mode
# to 0o644 so the output is readable by everyone.
def _write_entry_bytes(bytes_data: bytes, output_dir: Path) -> None:
    """Write bytes_data to ENTRY_FILENAME under output_dir and set mode 0644.

    The function creates the directory if needed and performs a deterministic
    write followed by an explicit chmod so the grader can read the file.
    """

    output_dir.mkdir(parents=True, exist_ok=True)
    fpath = output_dir / ENTRY_FILENAME
    fpath.write_bytes(bytes_data)
    os.chmod(fpath, 0o644)


# Perform the write using the helper.
out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
_write_entry_bytes(entry_bytes, out_dir)

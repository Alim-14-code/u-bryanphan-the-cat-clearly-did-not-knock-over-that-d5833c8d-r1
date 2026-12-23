#!/usr/bin/env python3
"""
Copy bundled entry.png to the output directory.
Output directory priority: MAKEFUN_OUTPUT_DIR > OUTPUT_DIR > /output
"""
import os
import sys
import shutil
import struct

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_SIZE = 1048576  # 1 MiB
MAX_DIM = 1024


def verify_png(path: str) -> tuple[int, int]:
    """Verify PNG file and return (width, height). Raises ValueError on failure."""
    with open(path, "rb") as f:
        # Check PNG magic bytes
        magic = f.read(8)
        if magic != PNG_MAGIC:
            raise ValueError(f"Invalid PNG magic bytes: {magic!r}")
        
        # Read IHDR chunk
        length_bytes = f.read(4)
        if len(length_bytes) < 4:
            raise ValueError("Truncated PNG: missing IHDR length")
        length = struct.unpack(">I", length_bytes)[0]
        
        chunk_type = f.read(4)
        if chunk_type != b"IHDR":
            raise ValueError(f"First chunk is not IHDR: {chunk_type!r}")
        
        ihdr_data = f.read(13)
        if len(ihdr_data) < 13:
            raise ValueError("Truncated IHDR chunk")
        
        width, height = struct.unpack(">II", ihdr_data[:8])
        
        if width > MAX_DIM or height > MAX_DIM:
            raise ValueError(f"Dimensions {width}x{height} exceed maximum {MAX_DIM}x{MAX_DIM}")
        
        return width, height


def main() -> int:
    # Determine output directory
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    
    # Source file is relative to this script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    source_path = os.path.join(script_dir, "entry.png")
    
    # Self-check: source exists and is non-empty
    if not os.path.exists(source_path):
        print(f"ERROR: Source file not found: {source_path}", file=sys.stderr)
        return 1
    
    source_size = os.path.getsize(source_path)
    if source_size == 0:
        print(f"ERROR: Source file is empty: {source_path}", file=sys.stderr)
        return 1
    
    # Verify PNG signature, dimensions, and size limit
    try:
        width, height = verify_png(source_path)
    except ValueError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 1
    
    if source_size > MAX_SIZE:
        print(f"ERROR: File size {source_size} bytes exceeds maximum {MAX_SIZE} bytes (1 MiB)", file=sys.stderr)
        return 1
    
    # Create output directory if needed
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError as e:
        print(f"ERROR: Cannot create output directory {output_dir}: {e}", file=sys.stderr)
        return 1
    
    # Copy file
    dest_path = os.path.join(output_dir, "entry.png")
    try:
        shutil.copy2(source_path, dest_path)
    except OSError as e:
        print(f"ERROR: Failed to copy: {e}", file=sys.stderr)
        return 1
    
    # Verify copy
    dest_size = os.path.getsize(dest_path)
    if dest_size != source_size:
        print(f"ERROR: Copy size mismatch: {dest_size} != {source_size}", file=sys.stderr)
        return 1
    
    print(f"Copied entry.png ({dest_size} bytes, {width}x{height}) to {dest_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
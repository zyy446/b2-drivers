#!/bin/bash
set -e

WS_DIR="$(cd "$(dirname "$0")" && pwd)/b2_ws"
SRC_DIR="$WS_DIR/src"

echo "=== clean b2_ws ==="

if [ -d "$WS_DIR/build" ]; then
    rm -rf "$WS_DIR/build"
    echo "  -> removed build/"
fi

if [ -d "$WS_DIR/devel" ]; then
    rm -rf "$WS_DIR/devel"
    echo "  -> removed devel/"
fi

cd "$SRC_DIR" 2>/dev/null || {
    echo "  -> src/ not found; nothing else to clean"
    exit 0
}

for link in zed_wrapper zed_nodelets zed_ros zed_interfaces zed-ros-interfaces; do
    if [ -L "$link" ]; then
        rm "$link"
        echo "  -> removed symlink $link"
    fi
done

echo "=== clean done ==="

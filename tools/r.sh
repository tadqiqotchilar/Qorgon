#!/bin/bash
# r.sh script args... : Blender'ni oynasiz ishga tushirish
s=$1; shift
timeout ${TMO:-110} "/c/Program Files/Blender Foundation/Blender 5.2/blender.exe" -b --factory-startup -P blender/$s.py -- "$@" 2>&1 | grep -E "^OK|FAIL|Error|error|line [0-9]|Warn.*attr" | grep -v HIP | head -${LINES_MAX:-25}

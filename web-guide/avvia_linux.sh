#!/bin/sh
guide_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
xdg-open "$guide_dir/index.html"

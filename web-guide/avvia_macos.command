#!/bin/sh
guide_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
open -a Safari "$guide_dir/index.html"

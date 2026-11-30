#!/bin/sh
guide_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
if command -v python3 >/dev/null 2>&1; then
	python3 "$guide_dir/serve.py" --lan
elif command -v python >/dev/null 2>&1 && python -c 'import sys;sys.exit(0 if sys.version_info[0] >= 3 else 1)' 2>/dev/null; then
	python "$guide_dir/serve.py" --lan
else
	echo "Serve Python 3 per avviare il server."
	echo "Puoi comunque aprire index.html direttamente nel browser del computer."
fi
printf '\nPremi Invio per chiudere. '
read -r reply

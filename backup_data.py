#!/usr/bin/env python3
"""Create a timestamped backup of files in DATA_DIR."""
import os, zipfile
from pathlib import Path
from datetime import datetime
root=Path(os.getenv("DATA_DIR","/data")).resolve()
backup_dir=root/"backups"; backup_dir.mkdir(parents=True,exist_ok=True)
target=backup_dir/f"ahr_backup_{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}.zip"
with zipfile.ZipFile(target,"w",zipfile.ZIP_DEFLATED) as archive:
    for item in root.rglob("*"):
        if item.is_file() and item != target and not any(x in {"backups","__pycache__"} for x in item.relative_to(root).parts):
            archive.write(item,item.relative_to(root))
print(f"Backup created: {target}")

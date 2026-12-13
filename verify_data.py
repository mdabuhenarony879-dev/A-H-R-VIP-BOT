#!/usr/bin/env python3
"""Read-only validation of the primary local database."""
import json, os
from pathlib import Path
root=Path(os.getenv("DATA_DIR","/data")); db_file=Path(os.getenv("DB_FILE",str(root/"bot_data.json")))
if not db_file.exists(): raise SystemExit(f"Database not found: {db_file}")
with db_file.open("r",encoding="utf-8") as f: data=json.load(f)
if not isinstance(data,dict): raise SystemExit("Database root is not a JSON object")
print("Database JSON: OK")
print("Settings revision:",data.get("settings_revision","legacy format"))
print("API/Capture panels:",len(data.get("bot_settings",{}).get("panels",[])))
print("Bulk inventory batches:",len(data.get("bulk_number_batches",{})))
for name in ("users_list.json","users_list.append","user_stats.json","user_balances_local.json","withdrawals_local.json","banned_users.json"):
 p=root/name; print(f"{name}: {'present' if p.exists() else 'not created yet'}")

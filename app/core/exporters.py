# app/core/exporters.py
import json
import os
from datetime import datetime

def export_json(obj, export_dir, fname_prefix="interview"):
    os.makedirs(export_dir, exist_ok=True)
    fname = f"{fname_prefix}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    path = os.path.join(export_dir, fname)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=2)
    return path
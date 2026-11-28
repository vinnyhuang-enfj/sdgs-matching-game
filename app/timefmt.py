"""資料庫的 completed_at 以 UTC（CURRENT_TIMESTAMP）儲存，顯示時一律轉為台灣時間（UTC+8）。"""
from datetime import datetime, timedelta

TAIPEI_OFFSET = timedelta(hours=8)


def to_taipei(value):
    if not value or not isinstance(value, str):
        return value
    text = value.strip().replace("T", " ").removesuffix("Z")
    for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M:%S.%f", "%Y-%m-%d %H:%M"):
        try:
            return (datetime.strptime(text, fmt) + TAIPEI_OFFSET).strftime("%Y-%m-%d %H:%M:%S")
        except ValueError:
            continue
    return value

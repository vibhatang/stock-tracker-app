from datetime import datetime, timezone

from fastapi import APIRouter, HTTPException

from data import INDICES
from fetcher import fetch_stocks

router = APIRouter(prefix="/api")


@router.get("/indices")
def get_indices():
    return {
        "indices": [
            {"id": idx_id, "name": meta["name"], "exchange": meta["exchange"]}
            for idx_id, meta in INDICES.items()
        ]
    }


@router.get("/indices/{index_id}/stocks")
def get_stocks(index_id: str):
    if index_id not in INDICES:
        raise HTTPException(status_code=404, detail=f"Index '{index_id}' not found")

    meta = INDICES[index_id]
    stocks = fetch_stocks(meta["tickers"], meta["fallback"])

    return {
        "index_id": index_id,
        "index_name": meta["name"],
        "stocks": stocks,
        "fetched_at": datetime.now(timezone.utc).isoformat(),
    }

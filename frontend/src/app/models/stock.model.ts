export interface StockIndex {
  id: string;
  name: string;
  exchange: string;
}

export interface Stock {
  ticker: string;
  company_name: string;
  price: number | null;
  change: number | null;
  change_pct: number | null;
  currency: string;
  source: 'live' | 'fallback' | 'unavailable';
}

export interface StocksResponse {
  index_id: string;
  index_name: string;
  stocks: Stock[];
  fetched_at: string;
}

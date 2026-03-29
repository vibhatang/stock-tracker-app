import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { StockIndex, StocksResponse } from '../models/stock.model';

// Reads from build-time env injection; falls back to localhost for local dev.
// On Vercel set environment variable: NG_APP_API_URL=https://your-render-url.onrender.com
const API_URL = (window as any).__env?.apiUrl ?? 'http://localhost:8000';

@Injectable({
  providedIn: 'root',
})
export class StockService {
  private http = inject(HttpClient);

  getIndices(): Observable<{ indices: StockIndex[] }> {
    return this.http.get<{ indices: StockIndex[] }>(`${API_URL}/api/indices`);
  }

  getStocks(indexId: string): Observable<StocksResponse> {
    return this.http.get<StocksResponse>(`${API_URL}/api/indices/${indexId}/stocks`);
  }
}

import { Component, OnInit, inject, signal } from '@angular/core';
import { StockService } from './services/stock';
import { StockIndex, Stock } from './models/stock.model';
import { IndexSelector } from './components/index-selector/index-selector';
import { StockList } from './components/stock-list/stock-list';

@Component({
  selector: 'app-root',
  imports: [IndexSelector, StockList],
  templateUrl: './app.html',
  styleUrl: './app.css',
})
export class App implements OnInit {
  private stockService = inject(StockService);

  indices = signal<StockIndex[]>([]);
  selectedIndex = signal<StockIndex | null>(null);
  stocks = signal<Stock[]>([]);
  status = signal<'idle' | 'loading' | 'success' | 'error'>('idle');
  errorMessage = signal('');
  fetchedAt = signal('');

  ngOnInit(): void {
    this.stockService.getIndices().subscribe({
      next: (res) => {
        this.indices.set(res.indices);
        if (res.indices.length > 0) {
          this.selectIndex(res.indices[0]);
        }
      },
      error: () => {
        this.errorMessage.set('Could not load indices. Is the backend running on port 8000?');
        this.status.set('error');
      },
    });
  }

  selectIndex(index: StockIndex): void {
    if (this.selectedIndex()?.id === index.id) return;
    this.selectedIndex.set(index);
    this.status.set('loading');
    this.stocks.set([]);

    this.stockService.getStocks(index.id).subscribe({
      next: (res) => {
        this.stocks.set(res.stocks);
        this.fetchedAt.set(res.fetched_at);
        this.status.set('success');
      },
      error: () => {
        this.errorMessage.set(`Failed to load stocks for ${index.name}.`);
        this.status.set('error');
      },
    });
  }
}

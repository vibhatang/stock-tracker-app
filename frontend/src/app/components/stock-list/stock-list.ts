import { Component, Input } from '@angular/core';
import { DecimalPipe, DatePipe, NgClass } from '@angular/common';
import { Stock } from '../../models/stock.model';

@Component({
  selector: 'app-stock-list',
  imports: [DecimalPipe, DatePipe, NgClass],
  templateUrl: './stock-list.html',
  styleUrl: './stock-list.css',
})
export class StockList {
  @Input() stocks: Stock[] = [];
  @Input() indexName = '';
  @Input() fetchedAt = '';
}

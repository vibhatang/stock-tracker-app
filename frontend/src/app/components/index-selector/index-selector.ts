import { Component, Input, Output, EventEmitter } from '@angular/core';
import { StockIndex } from '../../models/stock.model';

@Component({
  selector: 'app-index-selector',
  imports: [],
  templateUrl: './index-selector.html',
  styleUrl: './index-selector.css',
})
export class IndexSelector {
  @Input() indices: StockIndex[] = [];
  @Input() selectedIndex: StockIndex | null = null;
  @Output() indexSelected = new EventEmitter<StockIndex>();

  select(index: StockIndex): void {
    this.indexSelected.emit(index);
  }
}

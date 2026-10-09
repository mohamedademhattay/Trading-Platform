import { Component } from '@angular/core';

@Component({
  selector: 'app-profile',
  templateUrl: './profile.component.html',
  styleUrls: ['./profile.component.css']
})
export class ProfileComponent {
  client = {
    name: 'Marie Dubois',
    email: 'marie.dubois@email.com',
    balance: 2850.00,
    accountId: 'CPT-1248'
  };

  depositAmount = 100;
  binanceTxId = '';
  binanceNetwork = 'BEP20';
  message = '';
  messageType: 'success' | 'error' = 'success';

  get formattedBalance(): string {
    return this.client.balance.toFixed(2);
  }

  deposit(): void {
    this.message = '';

    if (this.depositAmount < 100) {
      this.messageType = 'error';
      this.message = 'Le dépôt minimum est de 100 €.';
      return;
    }

    if (!this.binanceTxId.trim()) {
      this.messageType = 'error';
      this.message = 'Entrez l’identifiant de transaction Binance (TxID).';
      return;
    }

    this.client.balance += this.depositAmount;
    this.messageType = 'success';
    this.message = `Dépôt de ${this.depositAmount.toFixed(2)} € ajouté après validation Binance.`;
    this.depositAmount = 100;
    this.binanceTxId = '';
  }
}

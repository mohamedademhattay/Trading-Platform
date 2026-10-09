import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable, of } from 'rxjs';

import { Agent } from '../models/agent';

const AGENTS: Agent[] = [
  {
    id: 'tx-001',
    name: 'TX-001',
    subtitle: 'Scalper Forex',
    specialty: 'Forex',
    monthlyReturn: 42,
    winRate: 74,
    maxDrawdown: 20,
    clients: 128,
    aum: 5.2,
    tenure: '18 mois',
    riskLevel: 'Élevé',
    minInvestment: 100,
    lockPeriodDays: 30,
    description: 'Stratégie de scalping Forex haute performance avec contrôle de risque.',
    performance: [150, 220, 140, 180, 160, 200, 220, 240, 190, 210, 230, 240, 250, 260, 220, 200, 190, 230, 240, 260, 280, 270, 290, 300, 280, 290, 310, 320, 330, 350],
  },
  {
    id: 'tx-002',
    name: 'TX-002',
    subtitle: 'Swing Trader',
    specialty: 'Indices',
    monthlyReturn: 68,
    winRate: 68,
    maxDrawdown: 30,
    clients: 94,
    aum: 3.9,
    tenure: '24 mois',
    riskLevel: 'Très élevé',
    minInvestment: 100,
    lockPeriodDays: 60,
    description: 'Stratégies swing indices très agressives avec rendement ultra-élevé.',
    performance: [180, 260, 220, 190, 230, 270, 290, 280, 310, 300, 330, 340, 320, 310, 330, 350, 360, 340, 320, 330, 340, 360, 380, 370, 390, 400, 380, 390, 410, 420],
  },
  {
    id: 'tx-003',
    name: 'TX-003',
    subtitle: 'Algo Conservative',
    specialty: 'Mixte',
    monthlyReturn: 21,
    winRate: 81,
    maxDrawdown: 10,
    clients: 176,
    aum: 6.5,
    tenure: '30 mois',
    riskLevel: 'Modéré',
    minInvestment: 100,
    lockPeriodDays: 30,
    description: 'Gestion algorithmique équilibrée rendement-risque sur plusieurs marchés.',
    performance: [100, 120, 110, 130, 140, 140, 150, 150, 160, 170, 170, 180, 180, 190, 200, 190, 190, 200, 210, 220, 220, 230, 230, 240, 240, 240, 250, 250, 260, 270],
  },
  {
    id: 'tx-004',
    name: 'TX-004',
    subtitle: 'Crypto Trader',
    specialty: 'Crypto',
    monthlyReturn: 114,
    winRate: 61,
    maxDrawdown: 45,
    clients: 58,
    aum: 2.4,
    tenure: '14 mois',
    riskLevel: 'Extrême',
    minInvestment: 100,
    lockPeriodDays: 45,
    description: 'Trader crypto ultra-agressif avec rendements exceptionnels et risques élevés.',
    performance: [220, 260, 280, 310, 350, 330, 340, 380, 420, 410, 400, 430, 450, 460, 440, 470, 480, 500, 490, 510, 520, 540, 550, 530, 560, 570, 590, 580, 600, 620],
  },
  {
    id: 'TX-005',
    name: 'TX-005',
    subtitle: 'Dividende & ETF',
    specialty: 'Commodités',
    monthlyReturn: 14,
    winRate: 88,
    maxDrawdown: 5,
    clients: 212,
    aum: 7.7,
    tenure: '42 mois',
    riskLevel: 'Faible',
    minInvestment: 100,
    lockPeriodDays: 15,
    description: 'Stratégie rendement sûre et durable basée sur ETF et dividendes.',
    performance: [80, 90, 100, 110, 110, 120, 120, 130, 130, 140, 140, 150, 150, 150, 160, 160, 170, 170, 170, 180, 180, 180, 190, 190, 190, 200, 200, 200, 210, 210],
  },
  {
    id: 'tx-006',
    name: 'TX-006',
    subtitle: 'Commodités',
    specialty: 'Commodités',
    monthlyReturn: 55,
    winRate: 71,
    maxDrawdown: 22,
    clients: 132,
    aum: 4.3,
    tenure: '20 mois',
    riskLevel: 'Élevé',
    minInvestment: 100,
    lockPeriodDays: 30,
    description: 'Trading haute performance sur énergie et métaux avec stratégies avancées.',
    performance: [140, 160, 180, 200, 190, 210, 220, 230, 240, 240, 250, 270, 260, 250, 260, 270, 280, 280, 290, 300, 290, 310, 320, 320, 330, 340, 340, 350, 350, 360],
  },
];

@Injectable({
  providedIn: 'root',
})
export class AgentService {
  constructor(private http: HttpClient) {}

  getAgents() {
    return of(AGENTS);
  }
}

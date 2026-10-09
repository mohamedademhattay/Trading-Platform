import { Component, OnInit } from '@angular/core';
import { ActivatedRoute } from '@angular/router';
import { AgentService } from '../../services/agent.service';
import { Agent } from '../../models/agent';

@Component({
  selector: 'app-agent-detail',
  templateUrl: './agent-detail.component.html',
  styleUrls: ['./agent-detail.component.css']
})
export class AgentDetailComponent implements OnInit {
  agent: Agent | undefined;
  investmentAmount: number = 0;
  projectedMonthlyGain: number = 0;
  projectedAnnualGain: number = 0;
  totalWithGains: number = 0;
  roiPercentage: number = 0;
  investmentValid: boolean = false;
  Math = Math; // Expose Math object to template

  constructor(
    private route: ActivatedRoute,
    private agentService: AgentService
  ) {}

  getRiskClass(): string {
    if (!this.agent) return '';
    return 'risk-' + this.agent.riskLevel.toLowerCase().replace(/ /g, '-');
  }

  get averagePerformance(): number {
    if (!this.agent?.performance?.length) return 0;
    return this.agent.performance.reduce((sum, value) => sum + value, 0) / this.agent.performance.length;
  }

  get minPerformance(): number {
    if (!this.agent?.performance?.length) return 0;
    return Math.min(...this.agent.performance);
  }

  get maxPerformance(): number {
    if (!this.agent?.performance?.length) return 0;
    return Math.max(...this.agent.performance);
  }

  ngOnInit(): void {
    const id = this.route.snapshot.paramMap.get('id');
    if (id) {
      this.agentService.getAgents().subscribe(agents => {
        this.agent = agents.find(a => a.id === id);
      });
    }
  }

  calculateGains(): void {
    if (this.agent && this.investmentAmount >= 100) {
      const monthlyRate = this.agent.monthlyReturn / 100;
      this.projectedMonthlyGain = this.investmentAmount * monthlyRate;
      this.projectedAnnualGain = this.projectedMonthlyGain * 12;
      this.totalWithGains = this.investmentAmount + this.projectedAnnualGain;
      this.roiPercentage = (this.projectedAnnualGain / this.investmentAmount) * 100;
      this.investmentValid = true;
    } else {
      this.projectedMonthlyGain = 0;
      this.projectedAnnualGain = 0;
      this.totalWithGains = 0;
      this.roiPercentage = 0;
      this.investmentValid = false;
    }
  }

  investNow(): void {
    if (this.investmentAmount >= 100) {
      alert(`Investissement de ${this.investmentAmount}€ confirmé!`);
      // TODO: Call backend API to create investment
    }
  }
}
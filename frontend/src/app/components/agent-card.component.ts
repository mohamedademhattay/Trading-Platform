import { Component, Input } from '@angular/core';
import { Agent } from '../models/agent';

@Component({
  selector: 'app-agent-card',
  templateUrl: './agent-card.component.html',
  styleUrls: ['./agent-card.component.css'],
})
export class AgentCardComponent {
  @Input() agent!: Agent;

  get riskClass(): string {
    switch (this.agent.riskLevel) {
      case 'Très faible':
        return 'low';
      case 'Faible':
        return 'low';
      case 'Modéré':
        return 'medium';
      case 'Élevé':
        return 'high';
      default:
        return 'very-high';
    }
  }
}

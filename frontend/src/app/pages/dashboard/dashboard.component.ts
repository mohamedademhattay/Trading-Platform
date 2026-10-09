import { Component, OnInit } from '@angular/core';
import { Agent } from '../../models/agent';
import { AgentService } from '../../services/agent.service';

@Component({
  selector: 'app-dashboard',
  templateUrl: './dashboard.component.html',
  styleUrls: ['./dashboard.component.css'],
})
export class DashboardComponent implements OnInit {
  agents: Agent[] = [];

  constructor(private agentService: AgentService) {}

  ngOnInit(): void {
    this.agentService.getAgents().subscribe((items) => {
      this.agents = items;
    });
  }
}

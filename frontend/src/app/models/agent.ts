export interface Agent {
  id: string;
  name: string;
  subtitle: string;
  specialty: string;
  monthlyReturn: number;
  winRate: number;
  maxDrawdown: number;
  clients: number;
  aum: number;
  tenure: string;
  riskLevel: string;
  minInvestment: number;
  lockPeriodDays: number;
  description: string;
  performance: number[];
}

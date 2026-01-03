import json
import datetime
from scipy.optimize import minimize
import numpy as np

class PayoutEngine:
    def __init__(self, base_rate=10.0):
        self.base_rate = base_rate # USD per carbon credit

    def calculate_payouts(self, community_data):
        """
        Optimizes payout distribution based on tree density and conservation effort.
        'community_data' is a list of dicts: [{'id': 1, 'tree_count': 100, 'risk_score': 0.1}, ...]
        """
        # Objective: Maximize conservation impact (simplified as weighted tree count)
        # constrained by budget
        
        # For simplicity, let's use a proportional distribution with a bonus for low risk
        payouts = []
        for community in community_data:
            performance_multiplier = 1.0 + (1.0 - community['risk_score'])
            amount = community['tree_count'] * self.base_rate * performance_multiplier
            payouts.append({
                'community_id': community['id'],
                'amount': round(amount, 2),
                'timestamp': datetime.datetime.now().isoformat()
            })
        
        return payouts

    def generate_audit_log(self, payouts, output_path):
        """
        Generates a JSON audit log for the calculated payouts.
        """
        log_data = {
            'batch_id': str(datetime.datetime.now().timestamp()),
            'generated_at': datetime.datetime.now().isoformat(),
            'total_amount': sum(p[ 'amount'] for p in payouts),
            'payouts': payouts
        }
        
        with open(output_path, 'w') as f:
            json.dump(log_data, f, indent=4)
        
        return log_data

if __name__ == "__main__":
    pe = PayoutEngine()
    
    # Mock community data
    data = [
        {'id': 'Village_A', 'tree_count': 150, 'risk_score': 0.05},
        {'id': 'Village_B', 'tree_count': 200, 'risk_score': 0.12},
        {'id': 'Village_C', 'tree_count': 80, 'risk_score': 0.02},
    ]
    
    payout_results = pe.calculate_payouts(data)
    pe.generate_audit_log(payout_results, 'payout_audit.json')
    print("Payout calculation and audit log generated.")

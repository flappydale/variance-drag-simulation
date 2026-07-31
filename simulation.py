import random
import statistics

def runsystem(pR, pReward, pWinrate, initial_balance=1000, trials=10000):
    money = initial_balance
    peak = money
    max_drawdown = 0
    hit_zero = False
    num_wins = 0
    
    for i in range(trials):
        risk = money * pR
        
        if random.random() < pWinrate:
            money += money * pReward
            num_wins += 1
        else:
            money -= risk
        
        if money > peak:
            peak = money
        
        if peak > 0:
            drawdown = (peak - money) / peak
            max_drawdown = max(max_drawdown, drawdown)
    
        if money <= 0:
            hit_zero = True
            money = 0
            break
    
    return money, max_drawdown, hit_zero, num_wins


def run_multiple_systems(system_name, pR, pReward, pWinrate, num_runs=1000, trials=10000):
    final_balances = []
    max_drawdowns = []
    bankruptcies = 0
    total_wins = 0
    
    for i in range(num_runs):
        final_balance, max_drawdown, hit_zero, num_wins = runsystem(
            pR, pReward, pWinrate, trials=trials
        )
        
        final_balances.append(final_balance)
        max_drawdowns.append(max_drawdown * 100)
        
        if hit_zero:
            bankruptcies += 1
        
        total_wins += num_wins
    
    avg_balance = statistics.mean(final_balances)
    median_balance = statistics.median(final_balances)
    std_dev = statistics.stdev(final_balances)
    min_balance = min(final_balances)
    max_balance = max(final_balances)
    avg_drawdown = statistics.mean(max_drawdowns)
    risk_of_ruin = (bankruptcies / num_runs) * 100
    expected_return = ((pWinrate * pReward) - ((1 - pWinrate) * pR)) * 100
    win_count_A = sum(1 for b in final_balances if b > 1000)
    
    return {
        'name': system_name,
        'pR': pR * 100,
        'pReward': pReward * 100,
        'pWinrate': pWinrate * 100,
        'expected_return': expected_return,
        'avg_final_balance': avg_balance,
        'median_final_balance': median_balance,
        'std_dev': std_dev,
        'min_balance': min_balance,
        'max_balance': max_balance,
        'avg_max_drawdown': avg_drawdown,
        'risk_of_ruin': risk_of_ruin,
        'bankruptcies': bankruptcies,
        'num_runs': num_runs,
        'total_wins': total_wins,
        'avg_wins_per_run': total_wins / num_runs
    }


def print_results(system_a, system_b):
    
    print("\n" + "="*80)
    print("VARIANCE DRAG SIMULATION - TRADING SYSTEMS COMPARISON")
    print("="*80)
    
    print("\n" + "-"*80)
    print("SYSTEM PARAMETERS")
    print("-"*80)
    
    print(f"\n{system_a['name']}:")
    print(f"  Risk per trade:     {system_a['pR']:.1f}%")
    print(f"  Reward per trade:   {system_a['pReward']:.1f}%")
    print(f"  Win rate:           {system_a['pWinrate']:.1f}%")
    print(f"  Expected return:    {system_a['expected_return']:.2f}%")
    
    print(f"\n{system_b['name']}:")
    print(f"  Risk per trade:     {system_b['pR']:.1f}%")
    print(f"  Reward per trade:   {system_b['pReward']:.1f}%")
    print(f"  Win rate:           {system_b['pWinrate']:.1f}%")
    print(f"  Expected return:    {system_b['expected_return']:.2f}%")
    
    print("\n" + "-"*80)
    print("RESULTS AFTER 1,000 SIMULATIONS (1,000 trades each)")
    print("-"*80)
    
    print(f"\n{system_a['name']}:")
    print(f"  Average final balance:     ${system_a['avg_final_balance']:,.2f}")
    print(f"  Median final balance:      ${system_a['median_final_balance']:,.2f}")
    print(f"  Best result:               ${system_a['max_balance']:,.2f}")
    print(f"  Worst result:              ${system_a['min_balance']:,.2f}")
    print(f"  Average max drawdown:      {system_a['avg_max_drawdown']:.2f}%")
    print(f"  Risk of Ruin:              {system_a['risk_of_ruin']:.2f}%")
    print(f"  Simulations ended in bankruptcy: {system_a['bankruptcies']}/1000")
    
    print(f"\n{system_b['name']}:")
    print(f"  Average final balance:     ${system_b['avg_final_balance']:,.2f}")
    print(f"  Median final balance:      ${system_b['median_final_balance']:,.2f}")
    print(f"  Best result:               ${system_b['max_balance']:,.2f}")
    print(f"  Worst result:              ${system_b['min_balance']:,.2f}")
    print(f"  Average max drawdown:      {system_b['avg_max_drawdown']:.2f}%")
    print(f"  Risk of Ruin:              {system_b['risk_of_ruin']:.2f}%")
    print(f"  Simulations ended in bankruptcy: {system_b['bankruptcies']}/1000")
    
    print("\n" + "-"*80)
    print("HEAD-TO-HEAD COMPARISON")
    print("-"*80)
    
    # COMPARISON
    results_a = [runsystem(system_a['pR']/100, system_a['pReward']/100, system_a['pWinrate']/100)[0] for _ in range(1000)]
    results_b = [runsystem(system_b['pR']/100, system_b['pReward']/100, system_b['pWinrate']/100)[0] for _ in range(1000)]
    
    wins_a = sum(1 for a, b in zip(results_a, results_b) if a > b)
    wins_b = 1000 - wins_a
    
    print(f"\n{system_a['name']} wins: {wins_a}/1000 ({wins_a/10:.1f}%)")
    print(f"{system_b['name']} wins: {wins_b}/1000 ({wins_b/10:.1f}%)")
    
    print("\n" + "="*80)


# ============================================================================
# set parameters
# ============================================================================

if __name__ == "__main__":
    
    system_a = run_multiple_systems(
        system_name="System A",
        pR=0.01, 
        pReward=0.02,
        pWinrate=0.5, 
        num_runs=1000,
        trials=1000
    )
    
    system_b = run_multiple_systems(
        system_name="System B",
        pR=0.01,  
        pReward=0.05,
        pWinrate=0.25,
        num_runs=1000,
        trials=1000
    )
    
    print_results(system_a, system_b)

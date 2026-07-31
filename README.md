# Variance Drag Simulation

## What is this?

This is a simulation I wrote to test an idea: **if two trading systems have the same expected return, why does one consistently make more money than the other?**

## The Setup

System A: (2R)
- Risk 1% per trade
- Reward 2% per trade 
- Win rate: 50%
- Expected profit: 0.5%

System B: (5R)
- Risk 1% per trade
- Reward 5% per trade
- Win rate: 25%
- Expected profit: 0.5%

They both have the exact same expected return, however one makes more than the other?

## Results

I ran 1000 simulations of 1000 trades each and I found that

- System A won: ~760 times
- System B won: ~240 times

System A clearly wins a majority of the times even though they have identical expected returns.


## Variance Drag

After using my simulation, I concluded that two trading systems can have the same expected profit, but one still  makes way more money than the other.

System A: wins 50% of the time, gains 2% per win, loses 1% per loss.
System B: wins only 25% of the time, but gains 5% per win, loses 1% per loss.

Both expect 0.5% profit, however when the simulation is run System A wins almost every time.

In System B is that you lose 3 times before you win once. Each loss shrinks your account. When you get the 5% win, you've already lost money which makes you recover less with your win. 
A 50% loss needs a 100% gain to break even.

System A wins consistently, so your money never becomes low enough for it to affect your gains.

Through testing, I found that the higher the risk, the better System A becomes over System B.
This means that with a low enough risk, System B is still viable, however System A will always be better in comparison.

Additionally, I found that the more trades you do, the variance drag increases and System A becomes even better than System B.

Finally, System A is much easier for human traders to execute. System B can cause a psychological stress on the trader as they lose time after time, causing them to question their system and feel worse about themselves. They might also abandon their system right before a winning streak.

## Conclusion

Therefore, I concluded that a system with a lower Reward:Risk Ratio and a higher winrate is superior to a system with a higher Reward:Risk Ratio and a lower winrate, even when the expected value is the same.









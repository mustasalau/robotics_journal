## Entries

### Week of 12/6 — Pathway stage: 0 (Start moving)

- **Hours spent:** 2.5
- **What I built or ran:** A Python 3.14 virtual environment (venv and pip); a Gymnasium CartPole-v1 script with rendering; hand-written control policies (not RL; nothing was learned). Repo: https://github.com/mustasalau/robotics_journal
  - Random agent: ~19 steps average. Episodes end on pole angle (past about 12 deg), not cart position.
  - Policy 1, push toward the side the pole leans (uses angle only): 45.8 average over 10 episodes. All ended on pole angle.
  - Policy 2, push toward the pole's swing (uses angular velocity only): 86.2 average. Episodes now end on cart position, because the policy never looks at where the cart is.
  - Pole-only simulation (no cart, no RL): the pole's fall time came out at 30 steps with half-length 0.5 and 42 with length 1, matching the cosh estimate; the ratio is about the square root of 2.
  - **Explain it like I'm telling a colleague:** Creating a policy starts with understanding the action and observation in your environment. After defining these, you work backwards and define the failure modes and their causes. Each solved failure mode tends to surface another. In this case, I solved the pole-falling failure mode and exposed the cart-position failure mode. Through iteration I went from 19 steps (random action) to 46 steps (pole angle policy) to 86 steps (pole angular velocity policy).
- **What I got stuck on and how I got unstuck:**
  - The step counter showed 9, 30, 42, 56, 90 because it was cumulative and never reset between episodes; subtracting consecutive values gave the real lengths.
  - My second policy gave the same 45.8 as the first. The if/elif chain followed the sign of the angle in the disagree cases, so it was the old policy in disguise. I fixed it to follow angular velocity.
  - Thought the force was 1 (the action label); the source says 10 N with 1.1 kg total, so a is about 9.09 m/s^2, not 0.99.
  - Thought the cart could reach the edge in 16 steps; it can't (0.46 m max), so the pole angle must end the episode.
  - Used pole length 1 instead of the half-length 0.5 in my simulation.
  - Seeding: reset(seed=42) seeds the environment's generator; the action space has its own generator, so it needed its own seed.
- **Did vs. read:** Did: set up the environment, ran CartPole, counted episodes, wrote and compared policies, simulated the pole. Read: Gymnasium docs and the CartPole source for the constants.
- **Claude's probing questions and my answers:** *(Mustapha to write)*
  1. The angular-velocity policy still fails by leaving the track. What information is it missing, and why can't tuning the same rule fix it?
  It is missing the cart position and velocity (observations 0 and 1). Tuning the same rule can't fix it because the rule is a function of the pole's angular velocity (and angle) only, so the same pole state gives the same action whether the cart is mid-track or at the edge. The policy always prioritizes saving the pole, even at the end of the track, and never addresses the cart.
  2. What would make you say a policy learned something, as opposed to being written by you? Which of the three policies comes closest?
  Learning is the policy implementing findings from previous episodes, in the form of stored state/reward pairs. None of the three policies learn; all are static. A "pick the best k" sweep on a rule like angle + k * angular velocity would count as a minimal form of learning: the signal is the score of previous runs, and what gets updated is k.
- **Interest check:** 4/5. Enjoyed working through the policies and defining failure modes.
- **Next week's concrete goal:** Stage 1 starts Dec 15. Finish Hugging Face Deep RL Course Unit 1 and start Unit 2 (Q-learning), reading the Cornell CS 4756 slides on MDPs and value functions alongside. Build: a seeded random-agent baseline on FrozenLake, with the average reward per episode plotted, so the Q-learning agent has something to beat.
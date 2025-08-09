import streamlit as st
import pandas as pd

# Page setup
st.set_page_config(page_title="Held–Karp Dynamic Programming for TSP", layout="centered")
st.title("🛠 Held–Karp Dynamic Programming for the Travelling Salesman Problem")

st.markdown("""
The **Travelling Salesman Problem (TSP)** seeks the shortest route visiting each city exactly once and returning to the start.  
The **Held–Karp algorithm** is an **exact** dynamic programming method that reduces redundant calculations compared to brute force.
""")

# Core Idea
st.header("💡 Core Idea")
st.markdown("""
Instead of exploring all permutations of cities (`O(n!)`), Held–Karp stores intermediate results in a **Dynamic Programming (DP) table** indexed by:
1. **Visited Cities** – represented as a bitmask (binary form).
2. **Current City** – the last city visited in the current path.
""")

# State Definition
st.header("📊 State Definition")
st.latex(r"dp[mask][i] = \text{Minimum cost to start at city 0, visit all in 'mask', and end at city i}")
st.markdown("""
- **mask**: Bitmask representing visited cities.  
- **dist[u][v]**: Distance between city `u` and city `v`.
""")

# Recurrence
st.header("🔄 Recurrence Relation")
st.latex(r"dp[mask][i] = \min_{j \in mask, j \neq i} \big[ dp[mask \setminus \{i\}][j] + dist[j][i] \big]")

# Base Case
st.header("🏁 Base Case")
st.latex(r"dp[1 << 0][0] = 0")
st.markdown("Only city 0 is visited at the start, with cost 0.")

# Final Answer
st.header("🎯 Final Answer")
st.latex(r"\min_{i \neq 0} \big[ dp[(1 << n) - 1][i] + dist[i][0] \big]")
st.markdown("This gives the minimum cost of visiting all cities and returning to the starting city.")

# Example
st.header("📌 Example with 4 Cities")
df = pd.DataFrame(
    [
        [0, 10, 15, 20],
        [10, 0, 35, 25],
        [15, 35, 0, 30],
        [20, 25, 30, 0]
    ],
    columns=["0", "1", "2", "3"],
    index=["0", "1", "2", "3"]
)
st.dataframe(df)

st.markdown("""
Optimal path found:
**Total cost** = 10 + 25 + 30 + 15 = **80**
""")

# Complexity
st.header("⚙️ Complexity")
st.markdown("""
- **Time**: O(n² × 2ⁿ)  
- **Space**: O(n × 2ⁿ)  
Best for **n ≤ 20** in competitive and research settings.
""")

# Advantages
st.header("✅ Advantages")
st.markdown("""
- Produces **exact** optimal solutions.  
- Avoids recomputation via overlapping subproblem storage.  
- Clear structure, easy to implement.
""")

st.success("This method is exact but only feasible for smaller n. For large-scale TSP, approximation or heuristic algorithms are preferred.")

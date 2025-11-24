# OR-Tools Price Optimization Examples

**Archived from Bitbucket repository: alanbld/or-tools**
**Last activity: September 18, 2017**
**Original framework: Google OR-Tools (2017 version)**

## Overview

This directory contains Python examples for price optimization problems originally developed using Google OR-Tools. The code demonstrates how to optimize pricing strategies for products with multiple categories and occupancy levels (likely hotel rooms or similar tiered pricing scenarios).

## Problem Domain

The examples solve a **price optimization problem** with the following characteristics:

- **Multiple categories**: Different product tiers (e.g., room types)
- **Multiple occupancy levels**: Different capacity configurations (e.g., single, double, triple occupancy)
- **Initial prices**: Base pricing for each category/occupancy combination
- **Price variations**: Required adjustments (increases or decreases)
- **Constraints**:
  - Prices must meet minimum targets after variations
  - Prices increase with higher occupancy (monotonic)
  - Prices increase with higher categories (monotonic)
  - Minimize deviation from initial prices
  - Minimize price "scattering" (variance)

## Google OR-Tools Features Used

### 1. Linear Programming (GLOP Solver)

**Files**: `pricesglop*.py`, `pricesjsonlp.py`

The GLOP solver was used for continuous optimization problems:

```python
from ortools.linear_solver import pywraplp
from ortools.linear_solver import linear_solver_pb2

solver = pywraplp.Solver('SolverName',
                         pywraplp.Solver.GLOP_LINEAR_PROGRAMMING)
```

**Features used**:
- **Continuous variables**: `solver.NumVar(min, max, name)` - variables that can take any real value within bounds
- **Linear constraints**: `solver.Constraint(min, max, name)` - inequalities and equalities
- **Linear objective function**: `solver.Objective()` with coefficients
- **Minimization**: `objective.SetMinimization()`
- **Solution verification**: `solver.VerifySolution()`
- **LP export**: `solver.ExportModelAsLpFormat()` - exports model in standard LP format

**GLOP** (Google Linear Optimization Package) is OR-Tools' proprietary linear programming solver, optimized for large-scale problems.

### 2. Constraint Programming (CP Solver)

**Files**: `pricescp.py`

The CP solver was used for integer optimization with complex constraints:

```python
from ortools.constraint_solver import pywrapcp

solver = pywrapcp.Solver("problem_name")
```

**Features used**:
- **Integer variables**: `solver.IntVar(min, max, name)` - discrete values only
- **Constraint posting**: `solver.Add(constraint)` - adds logical constraints
- **Sum constraints**: `solver.Sum(variables)` - aggregation
- **Absolute value**: `abs()` for distance calculations
- **Objective optimization**: `solver.Minimize(objective, step_value)`
- **Search strategy**: `solver.Phase()` with variable/value selection strategies
- **Solution collection**: `AllSolutionCollector()` to collect all feasible solutions

### 3. Data Input

All examples read JSON files with structured pricing data:

```json
{
  "Categories": 4,
  "Occupancies": 3,
  "InitialPrice": [...],
  "PriceVariation": [...]
}
```

## OR-Tools in 2024-2025: Still Relevant?

**Yes!** Google OR-Tools is still actively maintained and is now even more powerful:

### What's Changed (2017 → 2025)

1. **New CP-SAT Solver**: A revolutionary constraint programming solver that often outperforms commercial alternatives
2. **Better Python API**: More Pythonic interfaces and improved documentation
3. **Routing library improvements**: Enhanced vehicle routing capabilities
4. **Better performance**: Significant speed improvements across all solvers
5. **Active development**: Regular updates and community support

### Current OR-Tools Status

- **Repository**: https://github.com/google/or-tools
- **Actively maintained**: Yes (2024-2025)
- **License**: Apache 2.0 (free for commercial use)
- **Installation**: `pip install ortools`
- **Documentation**: https://developers.google.com/optimization

### Should You Still Use OR-Tools?

**Yes, especially if**:
- You need industrial-strength optimization
- You want free, open-source tools
- You need routing, scheduling, or constraint programming
- You prefer comprehensive, well-documented libraries

**The 2017 code would need updates**:
- Consider using CP-SAT instead of the old CP solver
- API improvements have made code simpler
- Better Python 3 support

## Modern Alternatives to OR-Tools

While OR-Tools is still excellent, here are alternatives for different use cases:

### Open Source Alternatives

#### 1. **PuLP** (Recommended for beginners)
```python
pip install pulp
```

- **Best for**: Linear and integer programming
- **Pros**: Simple API, lightweight, easy to learn
- **Cons**: Limited to LP/MIP problems
- **Use case**: When you only need LP/MIP and want simplicity
- **Default solver**: CBC (COIN-OR Branch and Cut)

**Example**:
```python
from pulp import *
prob = LpProblem("Problem", LpMinimize)
x = LpVariable("x", 0, None)
prob += x >= 5
prob.solve()
```

#### 2. **Pyomo**
```python
pip install pyomo
```

- **Best for**: Research, academia, flexible modeling
- **Pros**: Supports LP, MIP, NLP, stochastic programming; can switch solvers easily
- **Cons**: Steeper learning curve
- **Use case**: When you need maximum flexibility and solver independence

#### 3. **SciPy Optimization** (`scipy.optimize`)
```python
pip install scipy
```

- **Best for**: Small to medium problems, scientific computing
- **Pros**: Part of SciPy ecosystem, no extra dependencies
- **Cons**: Limited to smaller problems, no MIP support, only minimization
- **Use case**: When you're already using SciPy and have simple problems

#### 4. **CVXPY**
```python
pip install cvxpy
```

- **Best for**: Convex optimization problems
- **Pros**: Domain-specific language for convex problems
- **Cons**: Limited to convex problems
- **Use case**: When you have convex optimization problems

#### 5. **pymoo**
```python
pip install pymoo
```

- **Best for**: Multi-objective optimization
- **Pros**: Modern algorithms, visualization, decision making support
- **Cons**: Focused on evolutionary/metaheuristic approaches
- **Use case**: When you need to optimize multiple competing objectives

### Commercial Solvers (Industrial Use)

#### 1. **Gurobi**
- **License**: Commercial (free for academics)
- **Pros**: Fastest commercial solver, excellent support
- **Best for**: Large-scale industrial optimization
- **Website**: https://www.gurobi.com/

#### 2. **IBM CPLEX**
- **License**: Commercial (free for academics)
- **Pros**: Industry standard, robust, proven track record
- **Best for**: Enterprise applications
- **Website**: https://www.ibm.com/products/ilog-cplex-optimization-studio

### Rust Solutions

Rust has a growing ecosystem for optimization with performance benefits:

#### 1. **good_lp** (Recommended for Rust LP/MIP)
```toml
[dependencies]
good_lp = "1.7"
```

- **Best for**: Linear and mixed-integer programming in Rust
- **Pros**: User-friendly API, supports multiple solver backends (CBC, GLPK, HiGHS, Clarabel)
- **Cons**: Smaller ecosystem than Python alternatives
- **Use case**: When you need LP/MIP in Rust applications
- **Repository**: [rust-or/good_lp](https://github.com/rust-or/good_lp)

**Example**:
```rust
use good_lp::*;

let mut problem = ProblemVariables::new();
let x = problem.add(variable().min(0));
problem.optimise(x).solve()?;
```

#### 2. **lp-modeler**
```toml
[dependencies]
lp-modeler = "0.4"
```

- **Best for**: LP modeling with Rust
- **Pros**: Simple modeling API, CBC solver support
- **Cons**: Less active than good_lp
- **Repository**: [rust-or/rust-lp-modeler](https://github.com/rust-or/rust-lp-modeler)

#### 3. **HiGHS** (Bindings)
```toml
[dependencies]
highs = "1.7"
```

- **Best for**: High-performance parallel LP/MIP solving
- **Pros**: Fast, parallel solver, MIT licensed, written in C++ with Rust bindings
- **Cons**: Requires C++ dependencies
- **Use case**: When performance is critical

#### 4. **Clarabel**
```toml
[dependencies]
clarabel = "0.7"
```

- **Best for**: Convex optimization (pure Rust)
- **Pros**: Written entirely in Rust, no external dependencies, fast
- **Cons**: No integer variable support
- **Use case**: Convex optimization problems where you want pure Rust

#### 5. **argmin**
```toml
[dependencies]
argmin = "0.9"
```

- **Best for**: General optimization framework
- **Pros**: Pure Rust, wide range of algorithms, consistent interface
- **Cons**: Not specialized for LP/MIP
- **Use case**: Gradient-based optimization, minimization problems
- **Website**: [argmin-rs.org](https://argmin-rs.org/)

#### 6. **pcp** (Constraint Programming)
```toml
[dependencies]
pcp = "1.0"
```

- **Best for**: Constraint satisfaction problems (CSP)
- **Pros**: Pure Rust constraint programming
- **Cons**: Less mature than OR-Tools CP-SAT
- **Repository**: [ptal/pcp](https://github.com/ptal/pcp)

#### 7. **Ipopt** (Bindings)
```toml
[dependencies]
ipopt = "0.5"
```

- **Best for**: Nonlinear optimization
- **Pros**: Safe Rust bindings to mature C++ library
- **Cons**: Requires Ipopt C++ library installed
- **Use case**: Large-scale nonlinear constrained optimization

#### 8. **OpEn** (Optimization Engine)
```toml
[dependencies]
optimization_engine = "0.9"
```

- **Best for**: Embedded and real-time optimization
- **Pros**: Fast, generates C code, suitable for embedded systems
- **Cons**: Specialized use case
- **Website**: [OpEn Documentation](https://alphaville.github.io/optimization-engine/docs/openrust-basic)

### Why Consider Rust?

**Performance**: Rust often matches or exceeds C/C++ performance with memory safety guarantees.

**Deployment**: Single binary with no runtime dependencies makes deployment simpler.

**Safety**: Memory safety without garbage collection prevents entire classes of bugs.

**Concurrency**: Fearless concurrency enables efficient parallel optimization.

**Trade-offs**: Smaller ecosystem than Python, steeper learning curve, longer compile times.

## Recommendation Matrix

| Use Case | Recommended Tool | Reason |
|----------|-----------------|---------|
| Learning optimization | **PuLP** (Python) | Simplest to learn |
| Price optimization (like these examples) | **OR-Tools** or **PuLP** | Both handle LP/MIP well |
| Complex scheduling/routing | **OR-Tools** | Best-in-class routing library |
| Academic research | **Pyomo** | Solver flexibility, community |
| Small problems with SciPy | **scipy.optimize** | Already integrated |
| Industrial scale | **Gurobi** or **CPLEX** | Performance critical |
| Multi-objective optimization | **pymoo** | Specialized for this |
| Rust LP/MIP | **good_lp** | Best Rust LP library |
| Rust high-performance | **HiGHS** (Rust bindings) | Parallel solver |
| Rust pure/no deps | **Clarabel** | Pure Rust convex solver |
| Rust constraint programming | **pcp** | Pure Rust CSP |
| Systems/embedded optimization | **OpEn** (Rust) | Real-time, embedded |

## Migrating These Examples to Modern Tools

### Option 1: Update to Modern OR-Tools

The easiest path is updating to current OR-Tools:

1. Install: `pip install ortools`
2. Consider using CP-SAT for constraint programming instead of old CP solver
3. Update Python syntax (already Python 3 compatible)
4. Test with current version

### Option 2: Migrate to PuLP

For the linear programming examples (`pricesglop*.py`):

```python
from pulp import *

# Create problem
prob = LpProblem("PriceOptimization", LpMinimize)

# Define variables
finalPrice = LpVariable.dicts("price",
                               ((i,j) for i in range(rows) for j in range(cols)),
                               lowBound=0)

# Add constraints
for i in range(rows):
    for j in range(cols):
        prob += finalPrice[i,j] >= initialPrice[i][j] + variation[i][j]

# Solve
prob.solve()
```

### Option 3: Use SciPy for Simple Cases

For basic linear programming:

```python
from scipy.optimize import linprog

# Minimize c @ x
result = linprog(c, A_ub=A, b_ub=b, bounds=bounds)
```

### Option 4: Rewrite in Rust with good_lp

For performance-critical applications or Rust projects:

```rust
use good_lp::*;
use std::collections::HashMap;

fn main() -> Result<(), Box<dyn std::error::Error>> {
    // Create problem
    let mut vars = ProblemVariables::new();

    // Create 2D matrix of variables for final prices
    let mut final_prices = HashMap::new();
    for i in 0..rows {
        for j in 0..cols {
            let var = vars.add(variable()
                .min(initial_price[i][j] / 2.0)
                .name(format!("price_{}_{}", i, j)));
            final_prices.insert((i, j), var);
        }
    }

    // Create scattering variables
    let iscattering = vars.add(variable().min(0.0).max(0.4));
    let dscattering = vars.add(variable().min(0.0).max(0.2));

    // Build objective: minimize sum of prices + penalties
    let mut objective = Expression::from(iscattering * 10000.0 + dscattering * 45000.0);
    for i in 0..rows {
        for j in 0..cols {
            if price_variation[i][j] >= 0.0 {
                objective += final_prices[&(i, j)];
            }
        }
    }

    let solution = vars
        .minimise(objective)
        .using(default_solver)
        .solve()?;

    // Extract results
    for i in 0..rows {
        for j in 0..cols {
            let price = solution.value(final_prices[&(i, j)]);
            println!("Price[{}][{}] = {}", i, j, price);
        }
    }

    Ok(())
}
```

**Benefits of Rust version**:
- 10-100x faster execution
- Single binary deployment
- Memory safety guarantees
- No runtime dependencies

**Trade-offs**:
- More verbose code
- Longer development time
- Steeper learning curve

## Files in This Archive

- `pricesglop.py` - Main linear programming solver implementation
- `pricesglop_v01.py` through `pricesglop_v04.py` - Iterative improvements
- `pricescp.py` - Constraint programming implementation
- `pricesjsonlp.py` - JSON-based LP solver
- `pricevariation.py` - Price variation analysis
- `prices.py` - Basic price optimization
- `gen.py` - Data generation utility
- `priceincrease*.json` - Test data files
- `ort/` - Additional examples and data

## Running the Examples (Historical)

**Note**: These examples require OR-Tools from 2017. To run them today:

1. Install OR-Tools: `pip install ortools`
2. Install ujson: `pip install ujson`
3. Run with data file: `python pricesglop_v04.py priceincrease01.json`

**Expected issues**:
- Some API changes may have occurred since 2017
- Python 2 print statements may need adjustment
- Consider these as reference implementations, not production code

## Summary

This archive preserves price optimization examples from 2017 using Google OR-Tools. While the code is outdated, the optimization problems and approaches remain valid. OR-Tools is still an excellent choice in 2025, but alternatives like PuLP, Pyomo, and commercial solvers like Gurobi are also worth considering depending on your specific needs.

For new projects, consider:
1. **Modern OR-Tools** - if you want powerful, free optimization with great routing/scheduling
2. **PuLP** - if you want simplicity and only need LP/MIP
3. **Pyomo** - if you need flexibility to switch solvers
4. **Commercial solvers** - if performance is critical and you have budget

## Sources

- [MIP Solvers Guide: PuLP, CPLEX, Gurobi, OR-Tools, Pyomo](https://medium.com/operations-research-bit/mip-solvers-unleashed-a-beginners-guide-to-pulp-cplex-gurobi-google-or-tools-and-pyomo-0150d4bd3999)
- [PuLP and OR-Tools Alternatives - Stack Overflow](https://stackoverflow.com/questions/54226937/pulp-and-or-tools-alternatives)
- [Google OR-Tools vs Pyomo comparison](https://or.stackexchange.com/questions/9541/google-or-tools-vs-pyomo-and-other-commercial-solvers-for-solving-a-simple-maxim)
- [OR-Tools Official Documentation](https://developers.google.com/optimization)
- [Linear Programming with Python using PuLP](https://towardsdatascience.com/linear-programming-and-discrete-optimization-with-python-using-pulp-449f3c5f6e99/)
- [PuLP Official Documentation](https://coin-or.github.io/pulp/)
- [Real Python: Linear Programming Optimization](https://realpython.com/linear-programming-python/)
- [Python for Operations Research Wiki](https://wiki.python.org/moin/PythonForOperationsResearch)
- [Comparison of optimization software - Wikipedia](https://en.wikipedia.org/wiki/Comparison_of_optimization_software)
- [pymoo: Multi-objective Optimization](https://pymoo.org/)
- [pcp: Constraint Programming in Rust](https://github.com/ptal/pcp)
- [good_lp: Linear Programming for Rust](https://github.com/rust-or/good_lp)
- [rust-lp-modeler: LP Modeler in Rust](https://github.com/rust-or/rust-lp-modeler)
- [Ipopt Rust Bindings](https://docs.rs/ipopt/latest/ipopt/)
- [OpEn: Optimization Engine Documentation](https://alphaville.github.io/optimization-engine/docs/openrust-basic)
- [argmin: Optimization in Pure Rust](https://argmin-rs.org/)
- [HiGHS Rust Bindings](https://docs.rs/highs)
- [Constraint Solvers with Rust and WebAssembly](https://hugozap.com/posts/constraint-solvers-rust-wasm/)

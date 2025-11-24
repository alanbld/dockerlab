"""

  Google CP Solver.


"""
from __future__ import print_function
import sys
from ortools.constraint_solver import pywrapcp


def main(num_buses_check=0):

  # Create the solver.
  solver = pywrapcp.Solver("scheduling")

  # data
  initialPrice = [[8, 18, 24], [8, 18, 24], [10, 18, 28], [10, 20, 30], [11, 21, 31], [21, 101, 102], [20, 100, 100],[40, 100, 100], [60, 101, 120], [75, 143, 260], [100, 200, 320], [200, 300, 420], [210, 310, 450], [213, 313, 453]]
  increment = [[2, 4, 6], [4, 8, 10], [4, 8, 10], [5, 7, 7],[5, 10, 15], [0, 0, 0], [0, 0, 0], [110, -50, -20], [90, 0, 0], [-20, 0, 0], [0, 0, 0], [0, 0, 0], [-2, 0, 0], [-1, 0, 0]]
  columns = len(initialPrice[0])
  lines = len(initialPrice)
  print ("lines: %i" % lines)
  max_num = sum(sum(initialPrice,[])) * 2
  print ("max_num: {0}".format(max_num))
  print ("Initial Price:")
  print (initialPrice)

  # declare variables
  distance = ([[solver.IntVar(0, max_num, "distance{0}_{1}".format(i, j)) for j in range(columns)] for i in range(lines)])
  finalPrice = ([[solver.IntVar(0, max_num, "finalPrice{0}_{1}".format(i, j)) for j in range(columns)] for i in range(lines)])
  deviation = solver.IntVar(0, max_num, "deviation")
  x_flat = [finalPrice[i][j] for i in range(lines) for j in range(columns)]
  d_flat = [distance[i][j] for i in range(lines) for j in range(columns)]

  #
  # constraints
  #
  solver.Add(deviation == solver.Sum(d_flat))

  # Meet the initialPrice for this and the next time slot
  for i in range(lines):
    for j in range(columns):
       if (increment[i][j] != 0):
          solver.Add(finalPrice[i][j] >= (initialPrice[i][j] + increment[i][j]))
       else:
          solver.Add(finalPrice[i][j] >= (initialPrice[i][j]))

  for i in range(lines):
    for j in range(columns):
       if (increment[i][j] == 0):
          #solver.Add(distance[i][j] == ((finalPrice[i][j] - initialPrice[i][j]*(finalPrice[i][j] - initialPrice[i][j]))))
          solver.Add(distance[i][j] == (abs(finalPrice[i][j] - initialPrice[i][j])))

  # Each column price should be lower than the one to the right
  for i in range(lines):
    for j in range(columns - 1):
      solver.Add(finalPrice[i][j] <= finalPrice[i][j + 1])

  # Each row price should be lower than the one bellow
  for i in range(lines - 1):
    for j in range(columns):
      solver.Add(finalPrice[i][j] <= finalPrice[i + 1][j])

  #
  # solution and search
  #
  solution = solver.Assignment()
  solution.Add(x_flat)
  solution.Add(d_flat)
  solution.Add(deviation)

  collector = solver.AllSolutionCollector(solution)
  cargs = [collector]

  # objective
  objective = solver.Minimize(deviation, 1)
  cargs.extend([objective])

  solver.Solve(solver.Phase(d_flat,
                            solver.CHOOSE_FIRST_UNBOUND,
                            solver.ASSIGN_MIN_VALUE),
               cargs)

  num_solutions = collector.SolutionCount()
  num_buses_check_value = 0
  for s in range(num_solutions):
    print("finalPrice:", [[collector.Value(s, finalPrice[i][j]) for j in range(len(finalPrice[0]))] for i in range(len(finalPrice))], end=' ')
    print(" deviation:",  collector.Value(s, deviation))

  print()
  print("num_solutions:", num_solutions)
  print("failures:", solver.Failures())
  print("branches:", solver.Branches())
  print("WallTime:", solver.WallTime())
  print()
  if num_buses_check == 0:
    return 0

if __name__ == "__main__":
  print("Check for minimun number of buses")
  num_buses_check = main()
  print("... got ", num_buses_check, "buses")
  #print("All solutions:")
  #main(num_buses_check)

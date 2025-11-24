"""
  Google CP Solver.

"""
from __future__ import print_function
import sys
from ortools.constraint_solver import pywrapcp

import sys
import ujson
from collections import OrderedDict


def main():

  # Create the solver.
  solver = pywrapcp.Solver("price variation")

  if len(sys.argv) > 1:
    jsonfile = sys.argv[1];
    with open(jsonfile, encoding='utf-8') as json_data:
      data = ujson.load(json_data)
      #print(data)

      occupancies = data['Occupancies']
      categories = data['Categories']
      InitialPrice = [[0] * occupancies for i in range(categories)]
      PriceVariation = [[0] * occupancies for i in range(categories)]
      keys = data.keys();
      #print ("keys:", keys)
      for key in keys:
              #print (key)
              if type(data[key]) is int:
                  print () #(data[key], 'an int')
              else:
                for index0 in range(len(data[key])):
                  #print (data[key][index0])
                  category = data[key][index0]['Category']
                  occupancy = data[key][index0]['Occupancy']
                  value = data[key][index0]['value']
                  if key == 'InitialPrice':
                    InitialPrice[category][occupancy] = value
                  elif key == 'PriceVariation':
                    PriceVariation[category][occupancy] = value
                  else:
                    print ('unknown key %s' % key)

                  #for index, element in enumerate(data[key][index0]):
                    #print ("data[{0}][{1}][{2}]".format(key, index0, element), data[key][index0][element])
  columns = len(InitialPrice[0])
  lines = len(InitialPrice)
  #print ("lines: %i" % lines)
  max_num = sum(sum(InitialPrice,[])) * 2
  #print ("max_num: {0}".format(max_num))
  print ("Initial Price:")
  print (InitialPrice)

  # declare variables
  distance = ([[solver.IntVar(0, max_num, "distance{0}_{1}".format(i, j)) for j in range(columns)] for i in range(lines)])
  finalPrice = ([[solver.IntVar(0, max_num, "finalPrice{0}_{1}".format(i, j)) for j in range(columns)] for i in range(lines)])
  deviation = solver.IntVar(0, max_num, "deviation")
  scattering = solver.IntVar(0, 10, "scattering")
  x_flat = [finalPrice[i][j] for i in range(lines) for j in range(columns)]
  d_flat = [distance[i][j] for i in range(lines) for j in range(columns)]

  #
  # constraints
  #
  solver.Add(deviation == solver.Sum(d_flat))

  # Meet the InitialPrice for this and the next time slot
  for i in range(lines):
    for j in range(columns):
       if (PriceVariation[i][j] != 0):
          solver.Add(finalPrice[i][j] >= (InitialPrice[i][j] + PriceVariation[i][j] - scattering))
          solver.Add(finalPrice[i][j] <= (InitialPrice[i][j] + PriceVariation[i][j] + scattering))
       else:
          solver.Add(finalPrice[i][j] >= (InitialPrice[i][j]))

  for i in range(lines):
    for j in range(columns):
       if (PriceVariation[i][j] == 0):
          solver.Add(distance[i][j] == (abs(finalPrice[i][j] - InitialPrice[i][j])))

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
  solution.Add(scattering)

  collector = solver.AllSolutionCollector(solution)
  cargs = [collector]

  # objective
  #objective = solver.Minimize(deviation, 1)
  objective = solver.Minimize(scattering, 1)
  cargs.extend([objective])

  solver.Solve(solver.Phase(d_flat,
                            solver.CHOOSE_FIRST_UNBOUND,
                            solver.ASSIGN_MIN_VALUE),
               cargs)

  num_solutions = collector.SolutionCount()
  for s in range(num_solutions):
    print("finalPrice:", [[collector.Value(s, finalPrice[i][j]) for j in range(len(finalPrice[0]))] for i in range(len(finalPrice))], end=' ')
    print(" deviation:",  collector.Value(s, deviation))
    print(" scattering:",  collector.Value(s, scattering))

  print()
  print("num_solutions:", num_solutions)
  print("failures:", solver.Failures())
  print("branches:", solver.Branches())
  print("WallTime:", solver.WallTime())
  print()
  return 0

if __name__ == "__main__":
  print("Check for minimun number of variations")
  main()

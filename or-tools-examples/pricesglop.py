"""
  Google CP Solver.

"""
from __future__ import print_function
import sys
from ortools.linear_solver import pywraplp
from ortools.linear_solver import linear_solver_pb2

import sys
import ujson
from collections import OrderedDict

def RunLinearExampleCppStyleAPI(optimization_problem_type, initialp = [], pricev = []):
  """Example of simple linear program with the C++ style API."""
  print (initialp)
  print (pricev)
  columns = len(initialp[0])
  rows = len(initialp)
  constraint = []
  solver = pywraplp.Solver('RunLinearExampleCppStyle',
                           optimization_problem_type)
  infinity = solver.infinity()
  # continuous non-negative variables.
  finalPrice = [[solver.NumVar(initialp[i][j]/2, infinity, "finalPrice{0}_{1}".format(i, j)) for j in range(columns)] for i in range(rows)]
  iscattering = solver.NumVar(0, 0.4, 'iscattering')
  dscattering = solver.NumVar(0, 0.2, 'dscattering')


  # Minimize sum(finalPrice[i][j]) + scattering
  objective = solver.Objective()
  objective.SetCoefficient(iscattering, 10000)
  objective.SetCoefficient(dscattering, 45000)
  objective.SetMinimization()
  for i in range(rows):
    for j in range(columns):
      if pricev[i][j] > 0:
        objective.SetCoefficient(finalPrice[i][j], 1)
        constraint[0:0] = [solver.Constraint(initialp[i][j] + pricev[i][j], infinity, 'constraint{0:02d}'.format(len(constraint)))]
        constraint[0].SetCoefficient(finalPrice[i][j], 1)
        constraint[0].SetCoefficient(dscattering, pricev[i][j])
      elif pricev[i][j] == 0:
        objective.SetCoefficient(finalPrice[i][j], 1)
        constraint[0:0] = [solver.Constraint(-infinity, initialp[i][j] + pricev[i][j], 'constraint{0:02d}'.format(len(constraint)))]
        constraint[0].SetCoefficient(finalPrice[i][j], 1)
        constraint[0].SetCoefficient(iscattering, -(initialp[i][j] + pricev[i][j]))
        constraint[0:0] = [solver.Constraint(initialp[i][j] + pricev[i][j], infinity, 'constraint{0:02d}'.format(len(constraint)))]
        constraint[0].SetCoefficient(finalPrice[i][j], 1)
        constraint[0].SetCoefficient(dscattering, pricev[i][j])
      else:
        objective.SetCoefficient(finalPrice[i][j], 0)
        constraint[0:0] = [solver.Constraint(-infinity, initialp[i][j] + pricev[i][j], 'constraint{0:02d}'.format(len(constraint)))]
        constraint[0].SetCoefficient(finalPrice[i][j], 1)
        constraint[0].SetCoefficient(iscattering, -(initialp[i][j]))
      rowthreshold = 0#5
      colthreshold = 0#1
      if i < (rows - 1):
        constraint[0:0] = [solver.Constraint(rowthreshold, infinity, 'constraint{0:02d}'.format(len(constraint)))]
        constraint[0].SetCoefficient(finalPrice[i+1][j], 1)
        constraint[0].SetCoefficient(finalPrice[i][j], -1)
      if j < (columns - 1):
        constraint[0:0] = [solver.Constraint(colthreshold, infinity, 'constraint{0:02d}'.format(len(constraint)))]
        constraint[0].SetCoefficient(finalPrice[i][j+1], 1)
        constraint[0].SetCoefficient(finalPrice[i][j], -1)


  print(solver.ExportModelAsLpFormat(obfuscated=False))
  SolveAndPrint(solver, [finalPrice[i][j] for i in range(rows) for j in range(columns)] + [iscattering] + [dscattering], constraint)



def SolveAndPrint(solver, variable_list, constraint_list):
  """Solve the problem and print the solution."""
  print(('Number of variables = %d' % solver.NumVariables()))
  print(('Number of constraints = %d' % solver.NumConstraints()))

  result_status = solver.Solve()

  # The problem has an optimal solution.
  assert result_status == pywraplp.Solver.OPTIMAL

  # The solution looks legit (when using solvers others than
  # GLOP_LINEAR_PROGRAMMING, verifying the solution is highly recommended!).
  assert solver.VerifySolution(1e-7, True)

  print(('Problem solved in %f milliseconds' % solver.wall_time()))

  # The objective value of the solution.
  print(('Optimal objective value = %f' % solver.Objective().Value()))

  # The value of each variable in the solution.
  for variable in variable_list:
    val = variable.solution_value()
    if val < 1:
        print(('%s = %f' % (variable.name(), val)))
    else:
        print(('%s = %d' % (variable.name(), round(val))))

  #print('Advanced usage:')
  #print(('Problem solved in %d iterations' % solver.iterations()))
  #for variable in variable_list:
  #  print(('%s: reduced cost = %f' % (variable.name(), variable.reduced_cost())))
  #activities = solver.ComputeConstraintActivities()
  #for i, constraint in enumerate(constraint_list):
  #  print(('constraint %d: dual value = %f\n'
  #        '               activity = %f' %
  #        (i, constraint.dual_value(), activities[constraint.index()])))


def main():
  initialPrice = []
  PriceVariation = []
  all_names_and_problem_types = (
      list(linear_solver_pb2.MPModelRequest.SolverType.items()))

  if len(sys.argv) > 1:
    jsonfile = sys.argv[1];
    with open(jsonfile, encoding='utf-8') as json_data:
      data = ujson.load(json_data)

      occupancies = data['Occupancies']
      categories = data['Categories']
      InitialPrice = [[0] * occupancies for i in range(categories)]
      PriceVariation = [[0] * occupancies for i in range(categories)]
      keys = data.keys();
      for key in keys:
              if type(data[key]) is int:
                  print () #(data[key], 'an int')
              else:
                for index0 in range(len(data[key])):
                  category = data[key][index0]['Category']
                  occupancy = data[key][index0]['Occupancy']
                  value = data[key][index0]['value']
                  if key == 'InitialPrice':
                    InitialPrice[category][occupancy] = value
                  elif key == 'PriceVariation':
                    PriceVariation[category][occupancy] = value
                  else:
                    print ('unknown key %s' % key)

  columns = len(InitialPrice[0])
  lines = len(InitialPrice)
  max_num = sum(sum(InitialPrice,[])) * 2
  print ("Initial Price:")
  print (InitialPrice)

  print()

  for name, problem_type in all_names_and_problem_types:
    # Skip non-LP problem types.
    if not name.endswith('GLOP_LINEAR_PROGRAMMING'):
      continue
    # Skip problem types that aren't supported by the current binary.
    if not pywraplp.Solver.SupportsProblemType(problem_type):
      continue
    print(('\n------ Linear programming example with %s ------' % name))
    #RunLinearExampleNaturalLanguageAPI(problem_type)
    RunLinearExampleCppStyleAPI(problem_type, InitialPrice, PriceVariation)

  return 0

if __name__ == "__main__":
  print("Check for minimun number of variations")
  main()

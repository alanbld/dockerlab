initialPrice = [[8, 18, 24], [8, 18, 24], [10, 18, 28], [10, 20, 30], [11, 21, 31], [21, 101, 102], [20, 100, 100],[40, 100, 100], [60, 101, 120], [75, 143, 260], [100, 200, 320], [200, 300, 420], [210, 310, 450], [213, 313, 453]]
increment = [[2, 4, 6], [4, 8, 10], [4, 8, 10], [5, 7, 7],[5, 10, 15], [0, 0, 0], [0, 0, 0], [110, -50, -20], [90, 0, 0], [-20, 0, 0], [0, 0, 0], [0, 0, 0], [-2, 0, 0], [-1, 0, 0]]
#distance = [[print ("initialPrice[{0}][{1}] = {3}".format(i, j, initialPrice[i][j])) for j in range(2)] for i in range(2)]
distance = [[print ('	{{"value": {2}, "Category": {0}, "Occupancy": {1}}},'.format(i, j, initialPrice[i][j])) for j in range(len(initialPrice[0]))] for i in range(len(initialPrice))]
print ()
distance = [[print ('	{{"value": {2}, "Category": {0}, "Occupancy": {1}}},'.format(i, j, increment[i][j])) for j in range(len(increment[0]))] for i in range(len(increment))]

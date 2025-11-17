
#good code keep it up!!
v1 = [1, 2]
v2 = [5, 7]

if((v2[0]/v1[0]) == (v2[1]/v1[1])): #parallel vector
	print("Vectors are parallel, therefore their product = product of thir magnitudes")
	
else:
	dot_prod = v1[0]*v2[0] + v1[1]*v2[1]
	print ("Dot Product is: ", dot_prod)
	print("This code doesn't particularly consider parallel vectors")


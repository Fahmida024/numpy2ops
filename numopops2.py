import numpy as np
array1=np.array([6,2,8,3,1,5,9,11,15,12])
print(array1.size)


#phone shop scenario
price=np.array([969,600,450,300,500])
quantity=np.array([10,12,7,10,9])
print(price)
print(quantity)

individualprice=price*quantity
print(individualprice)

totalvalue=np.sum(individualprice)
print('The total value of the shop is;', totalvalue)

#the avarge price
avarageprice=np.mean(price)
roundedvalue=round(avarageprice)
print('The avarage price of a phone is;', roundedvalue)

#most and least expensive
highest=np.max(price)
print('The most expensive phone is;', highest)
lowest=np.min(price)
print('The least expensive phone is;', lowest)



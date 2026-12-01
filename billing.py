import sys
name = sys.argv[1]
price = float(sys.argv[2])
litres = float(sys.argv[3])

total_payment = float(price) * float(litres)
print("total no of litres:", litres)
print("total payment:", total_payment)
print("price per litre:", price)


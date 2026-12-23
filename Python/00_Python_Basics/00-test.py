# def count(data, target):
# 	n = 0
# 	for i in data:
# 		if i == target:
# 			n += 1
# 	return n

age = int(input("Enter your age in years: "))
max_heart_rate = 206.9 - (0.67 * age)               # As per Med Sci Sports Exerc
target = 0.65 * max_heart_rate
print("Your target fat-burning heart rate is", target)

# A.-Codeforces-Checking-
t = int(input())
for _ in range(t):
	n = input().strip()
	target = "codeforces"
	if n in target and len(n) == 1:
		print("Yes")
	else:
		print("No")

n = int(input())

dictonary = {}
for _ in range(n):
  a, b = input().split()
  dictonary[a] = b
  dictonary[b] = [a]
  
word = input()
if word in dictonary:
  print(dictonary[word])
else:
  print(word)
  
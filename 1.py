string = input()
words = string.split()
result = {}

for word in words:
  if word not in result:
    result[word] = 1
  else:
    result[word] += 1
    
result_sort = sorted(result.items(), key=lambda x: x[1], reverse=True)

for result in result_sort:
    print(result[0])

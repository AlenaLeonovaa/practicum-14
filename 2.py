n = int(input())
dictionary = {}
for a in range(n):
  string = input().split()
  dictionary[string[0]] = string[1]
  
text = input().split()

result = []
for word in text:
  if word in dictionary:
    result.append(dictionary[word])
  else:
    result.append(word)
    
print(''.join(result))

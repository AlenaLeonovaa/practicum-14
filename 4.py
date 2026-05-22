n = int(input())
dictionary = {}
for _ in range(n):
  string = input().split()
  dictionary[string[0]] = string[1:]
  
word = input()

for form, items in dictionary.items():
  if word in items:
    print(form)
    break
    
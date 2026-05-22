def cout_child(name, tree):
  result = 0
  if name in tree:
    for kid in tree[name]:
      result += 1
      result += cout_child(kid, tree)
  return(result)
  
n = int(input())
tree = {}

for _ in range(n):
  parent, kid = input().split()
  if parent not in tree:
    tree[parent] = []
  tree[parent].append(kid)
  
name = input()
print(cout_child(name, tree))

n = int(input())  
m = int(input())

cities = {}
city_index = 0

roads = []
for _ in range(m):
    c1, c2, d = input().split()
    d = int(d)
    roads.append((c1, c2, d))
    if c1 not in cities:
        cities[c1] = city_index
        city_index += 1
    if c2 not in cities:
        cities[c2] = city_index
        city_index += 1

INF = 10**9
dist = [[INF] * n for _ in range(n)] # создаем таблицу с бесконечностями
for i in range(n):
    dist[i][i] = 0

for c1, c2, d in roads:
    i, j = cities[c1], cities[c2]
    dist[i][j] = d
    dist[j][i] = d  

for k in range(n): 
    for i in range(n):  # от куда
        for j in range(n): # куда
            if dist[i][k] + dist[k][j] < dist[i][j]: # если i-k-j короче i-j
                dist[i][j] = dist[i][k] + dist[k][j]

last_line = input().split()
c1, c2 = last_line[0], last_line[1]

result = dist[cities[c1]][cities[c2]]
print(result)

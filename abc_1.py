def check_area(row, col, radius):
    destroyed_loc = []
    for i in range(row - radius, row + radius + 1):
        if i < 0:
            continue
        elif i >= n:
            break
        for j in range(col - radius, col + radius + 1):
            if j < 0:
                continue
            elif j >= n:
                break
            if grid[i][j] == 1:
                destroyed_loc.append([j, n - 1 - i]) 
    return len(destroyed_loc), destroyed_loc


    
n=int(input("Enter the size of the grid: "))
m=int(input("Enter the blast radius: "))

grid=[]
for _ in range(n):
    row=list(map(int,input().split()))
    grid.append(row)

max_damage=0
dropping_loc=[-1,-1]
max_area=[]
for i in range(n):
    for j in range(n):
        if grid[i][j]==1:
            damage,damaged_area=check_area(i,j,m)
            if(damage>max_damage):
                max_damage=damage
                max_area=damaged_area
                dropping_loc=[j,n-1-i]

print(f"The bomb should be dropped on {dropping_loc} for maximum damage")
print(f"The bomb affects {max_damage} locations and the co-ors affected are {max_area}")
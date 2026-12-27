"""1. Find elements common to all three sets.
2. Find elements present in A and B but not in C.
3. Find elements present in C but not in A.
4. Find all unique elements across the three sets.
5. Count the total unique elements."""
a = {10, 20, 30, 40, 50}
b = {20, 30, 40, 60, 70}
c = {30, 40, 60, 80, 90}
e=set()
d=set()
v=set()

for i in a:
    if i in b and i in c:
        e.add(i) 
    if i in b:
        if i not in c:
            d.add(i)
for i in c:
    if i not in a:
        v.add(i)
print(v)

print(e)
print(d)
f=set()
f=b.union(a)

h=f.union(c)
print(h)
print(len(h))
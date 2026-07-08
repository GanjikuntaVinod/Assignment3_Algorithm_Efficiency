import random
import string
import time
import matplotlib.pyplot as plt


# =====================================================
# Hash Table
# =====================================================

class HashTable:
    def __init__(self,size):
        self.size=size
        self.table=[[] for _ in range(size)]
        self.count=0
        
    def hash_function(self,key):
        return hash(key)%self.size

    def insert(self,key,value):
        index=self.hash_function(key)
        bucket=self.table[index]
        for i,(k,v) in enumerate(bucket):
            if k==key:
                bucket[i]=(key,value)
                return
        bucket.append((key,value))
        self.count+=1
        
    def search(self,key):
        index=self.hash_function(key)
        bucket=self.table[index]
        for k,v in bucket:
            if k==key:
                return v
        return None
        
    def delete(self,key):
        index=self.hash_function(key)
        bucket=self.table[index]
        for i,(k,v) in enumerate(bucket):
            if k==key:
                bucket.pop(i)
                self.count-=1
                return True
        return False

    def load_factor(self):

        return self.count/self.size

    def collision_count(self):

        collisions=0

        distribution=[]

        for bucket in self.table:

            distribution.append(len(bucket))

            if len(bucket)>1:

                collisions+=len(bucket)-1

        return collisions,distribution


# =====================================================
# Demonstration
# =====================================================

table=HashTable(101)

for i in range(300):

    key="".join(random.choices(string.ascii_letters,k=8))

    table.insert(key,i)

print()

print("Load Factor")

print(table.load_factor())

collisions,distribution=table.collision_count()

print("Total Collisions:",collisions)


# =====================================================
# Search Benchmark
# =====================================================

sizes=[100,300,500,700,1000]

times=[]

loads=[]

collision_values=[]

for n in sizes:

    h=HashTable(211)

    keys=[]

    for i in range(n):

        k="".join(random.choices(string.ascii_letters,k=8))

        keys.append(k)

        h.insert(k,i)

    start=time.perf_counter()

    for key in keys:

        h.search(key)

    end=time.perf_counter()

    times.append(end-start)

    loads.append(h.load_factor())

    c,d=h.collision_count()

    collision_values.append(c)


plt.figure(figsize=(8,5))

plt.plot(loads,
         times,
         marker='o')

plt.xlabel("Load Factor")

plt.ylabel("Search Time")

plt.title("Load Factor vs Search Performance")

plt.grid(True)

plt.savefig("results/load_factor_analysis.png")

plt.show()


plt.figure(figsize=(8,5))

plt.bar(range(len(collision_values)),
        collision_values)

plt.xticks(range(len(sizes)),sizes)

plt.xlabel("Number of Elements")

plt.ylabel("Collisions")

plt.title("Collision Distribution")

plt.grid(True)

plt.savefig("results/collision_distribution.png")

plt.show()

print("\nHash Table Analysis Completed.")

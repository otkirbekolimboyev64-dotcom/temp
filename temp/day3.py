#  sonlar bilan ishlash
a = 20
b = 5.5
print(type(a))
print(type(b))

mevalar = [ 'olma', 'anjir', 'shaftoli', 'anor']
print(mevalar[0].upper())
print(mevalar[1].upper())
mevalar = ['olma', 'anjir', 'shaftoli', 'anor']

mevalar.append('uzum')
print(mevalar)

mevalar = ['olma', 'anjir', 'shaftoli', 'anor']
mevalar.insert( 2, "banan")
print(mevalar)


del mevalar[3]
print(mevalar)

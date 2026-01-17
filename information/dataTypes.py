a = 50
b = 10.02
c = int(50.09)
d = float(50.0)
e = 'this is a sting'
f = "this is a sting"
g = '''\
this is a sting
'''
h = 'this is \nnew a line'
j = 'this is \\n new a line'

greeting = 'Hello'
l = 'this is the old way to say %s' % greeting
newGreeting = 'new way'
m = 'this is the {} way to say {}'.format(greeting,newGreeting)
n = (1,2,3,4,5)
o = [1,2,3,4,5]
o.append(6)
p = [1,2,3,4,5]
q = [1,2,3,4,5]
r = [1,2,3,4,5]
s = [1,2,3,4,5]
t = {'one':1,'two':2,'three':3,'four':4,'five':5}
v = {'id':1, 'Name': 'Martin'}
dictionary = dict(

    name = 'Martin',
    age = 41,

)

boolean = True

test1, test2 = 0, 1

print(type(a), a)
print(type(b), b)
print(type(c), c)
print(type(d), d)
print(type(e), e)
print(type(f), f)
print(type(g), g)
print(type(h), h)
print(type(j), j)
print(type(l), l)
print(type(m), m)
print(type(n), n)
print(type(o), o)
print(type(p), p[3])
print(type(q), q[0:2])
print(type(r), r[1:])
print(type(s), s[:3])
print(type(t), t)
print(type(v), v)
print(type(dictionary), dictionary)
print(type(boolean), boolean)

if test1 == test2:
    print(True)
else:
    print(False)
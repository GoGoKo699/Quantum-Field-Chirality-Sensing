from math import ceil
for n in range(1,151):
    for b in range(1,n+1):
        assert ceil(n/b)*(2*b)**4 <= 32*n*b**3
for m in [2,4,8,16,32]:
    for b in [1,m,m*m,2*m*m]:
        t=1/(m*m)
        k=min(b,m*m)
        assert abs(k/(k*t)**4/max(1/t,1/(b**3*t**4))-1)<1e-12
print('Adaptive grouping bound and coherent saturation verified')

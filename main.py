from re import*;from os import listdir
f=listdir('/input')[0];open('/output/'+f[:-3]+'.out','w').write(str(sum(map(int,findall(r'took=(\d{1,30})ms',open('/input/'+f).read())))))

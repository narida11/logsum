from os import listdir;from re import*
f,=listdir('/input');open('/output/'+f[:-3]+'.out','w').write(str(sum(map(int,findall(r'took=(\d{1,30})ms',open('/input/'+f).read())))))

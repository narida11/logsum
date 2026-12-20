# Smallest log timing extractor: sum every took=<1-30 digits>ms value,
# exactly as the rules count it (lowercase, no spaces, no other units).
from os import listdir
from re import findall

name, = listdir('/input')
text = open('/input/' + name).read()
total = sum(map(int, findall(r'took=(\d{1,30})ms', text)))
open('/output/' + name[:-3] + '.out', 'w').write(str(total))

s="the cat sat on the mat"
from collections import Counter
dup=[c for c,n in cou
     nter(s).items() if n>1]

# import os
# import glob
from pathlib import Path


def glob_search(fld, search):
    p = Path(fld)
    for n in p.glob(search):
        print(n)


# glob_search('./files/', '*.txt')
glob_search('./files/', '*_*_*.txt')

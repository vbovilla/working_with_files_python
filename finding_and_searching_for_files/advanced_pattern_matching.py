import os
import fnmatch


def advanced_match(fld, search):
    print('folder to search in: ', fld)
    for fn in os.listdir(fld):
        # print(fn)
        if fnmatch.fnmatch(fn, search):
            print(fn)


# advanced_match('./files/', '*.txt')
# advanced_match('./files/', '*.csv')
advanced_match('./files/', '*2_*_*.csv')

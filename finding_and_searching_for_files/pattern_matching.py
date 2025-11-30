import os
import fnmatch


def match(fld, search):
    for fn in os.listdir(fld):
        if fnmatch.fnmatch(fn, search):
            print(fn)


# match('./', '*.py')

match('./', '*using*.py')

# fnmatch is more powerful and versatile than startswith and endswith

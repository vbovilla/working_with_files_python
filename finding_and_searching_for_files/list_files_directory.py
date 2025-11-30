import os


def list_dir(fodler):
    for fn in os.listdir(fodler):
        print(fn)


list_dir(".")

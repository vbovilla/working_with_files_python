import os


def traversing(fld):
    for root, dirs, files in os.walk(fld):
        print(f'Current directory: {root}')
        print(f'Subdirectories: {dirs}')
        print(f'Files: {files}')


traversing('./files/')

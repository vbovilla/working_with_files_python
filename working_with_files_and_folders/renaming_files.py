import os
from pathlib import Path


def rename_file_1(src, dst):
    os.rename(src, dst)


def rename_file_2(src, dst):
    temp = Path(src)
    temp.rename(dst)


# rename_file_1('./files/text.txt', './files/test.txt')
# rename_file_1('./files/test.txt', './files/text.txt')

# rename_file_2('./files/text.txt', './files/test.txt')
rename_file_2('./files/test.txt', './files/text.txt')

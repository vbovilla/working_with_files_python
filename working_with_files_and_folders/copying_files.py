import shutil


def copy_files(src, dst):
    shutil.copy(src, dst)


def copy_folder(src, dst):
    shutil.copytree(src, dst)


# copy_files('./files/01_file.csv', './backup/')
copy_folder('./files/', './backup/')

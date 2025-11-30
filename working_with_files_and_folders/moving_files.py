import shutil


def move_files(src, dst):
    shutil.move(src, dst)


# move_files('./files/01_file.csv', './backup/')

# we can use the same code to move the files and folders
# move_files('./files/', './backup/')
move_files('./backup/', './files/')

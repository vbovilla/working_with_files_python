import os


def remove_file(f):
    if os.path.exists(f):
        if os.path.isfile(f):
            try:
                os.remove(f)
            except OSError as e:
                print('Error: {f} : {e.strerror}')
        else:
            print(f'Error: {f} is not a file')
    else:
        print(f' {f} does not exists')


# remove_file('./files/abc.txt') # pass a file or folder which is not existing
# remove_file('./files/test')  # pass a folder
remove_file('./files/text.txt')

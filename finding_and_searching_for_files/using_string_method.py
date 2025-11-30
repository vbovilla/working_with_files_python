import os


def ends_with(fld, search):
    for fn in os.listdir(fld):
        if fn.endswith(search):
            print(fn)


def starts_with(fld, search):
    for fn in os.listdir(fld):
        if fn.startswith(search):
            print(fn)


ends_with('./', '.txt')  # return all files ending with extension: .txt
ends_with('./', '.py')  # returns all files ending with extension: .py

# starts_with('./', 'using') # return all files starting with 'using'

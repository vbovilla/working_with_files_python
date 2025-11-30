import zipfile

to_add = [
    './files/subdirectories/01_file_test.csv',
    './files/subdirectories/01_file_test.txt'
]


def add_files_to_archive(zipf, files, opt):
    with zipfile.ZipFile(zipf, opt) as archive:
        for f in files:
            lst = archive.namelist()
            if not f in lst:
                archive.write(f)
            else:
                print(f'File exists in zip: ', {f})


add_files_to_archive('./files.zip', to_add, 'a')

import zipfile

to_zip = [
    './files/01_file.csv',
    './files/01_file.txt',
    './files/01_file_test.csv',
    './files/01_file_test.txt',
    './files/01_test.csv',
    './files/01_test.txt',
    './files/01_test_file.csv',
    './files/01_test_file.txt',
    './files/02_file.csv',
    './files/02_file.txt',
    './files/02_file_test.csv',
    './files/02_file_test.txt',
    './files/02_test.csv',
    './files/02_test.txt',
    './files/02_test_file.csv',
    './files/02_test_file.txt',
]


def create_archvie(zipf, files, opt):
    with zipfile.ZipFile(zipf, opt, allowZip64=True) as archive:
        for f in files:
            archive.write(f)


create_archvie('./files.zip', to_zip, 'w')

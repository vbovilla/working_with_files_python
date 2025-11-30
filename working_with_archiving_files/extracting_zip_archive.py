import zipfile


# following method extracts a specified file from the zipfile if present to the specified destionation path
def extract_file(zipf, fn, path):
    with zipfile.ZipFile(zipf, 'r') as archive:
        archive.extract(fn, path=path)


# following method extracts all files from specified zipfile into a specified destination path
def extract_all(zipf, path):
    with zipfile.ZipFile(zipf, 'r') as archive:
        archive.extractall(path=path)


# extract_file('./files.zip', 'files/01_file.csv', 'extracted')
extract_all('./files.zip', 'extracted')

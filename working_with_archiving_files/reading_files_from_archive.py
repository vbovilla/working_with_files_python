import zipfile


def read_archive(zipf):
    with zipfile.ZipFile(zipf, 'r') as archive:
        lst = archive.namelist()
        for l in lst:
            l_zipinfo = archive.getinfo(l)
            print(f'{l} -> {l_zipinfo.file_size} bytes, {l_zipinfo.compress_size}')


read_archive('./files.zip')

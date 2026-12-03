import csv


def read_csv(file):
    reader = csv.reader(file)
    header = next(reader)
    return header, reader

from .check_age import check_age
from .exceptions import NumberCantBeNegativeException
from .ini_data import data, person
from .read_csv import read_csv

__all__ = ["check_age", "data", "person", "read_csv", "NumberCantBeNegativeException"]

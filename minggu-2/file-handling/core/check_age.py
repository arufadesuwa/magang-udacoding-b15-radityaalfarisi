import logging

from .exceptions import NumberCantBeNegativeException

logger = logging.getLogger(__name__)


def check_age(age):
    if not isinstance(age, int):
        raise TypeError("age should an integer")
    if age < 0:
        raise NumberCantBeNegativeException("Age cant negative")

    try:
        if age > 17:
            return 'diatas umur'
        else:
            return 'dibawah umur'
    finally:
        logger.debug("checking done")

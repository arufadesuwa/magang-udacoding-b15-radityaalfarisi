class NumberCantBeNegativeException(Exception):
    """Dilempar saat angka yang seharusnya >= 0 bernilai negatif."""

    def __init__(self, message: str = "Number can't be negative"):
        super().__init__(message)
        self.message = message

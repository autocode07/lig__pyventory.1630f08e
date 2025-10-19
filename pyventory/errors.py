import six


class PyventoryError(Exception):

    def __str__(self):

        return self.args[0].format(*self.args[1:])


class ValueSubstitutionError(PyventoryError):
    pass


class PropertyIsNotImplementedError(PyventoryError):
    pass

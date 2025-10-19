import six


class PyventoryError(Exception):

    def __str__(self):
        """TODO: Implement this function"""
        if self.args:
            return str(self.args[0])
        return ""


class ValueSubstitutionError(PyventoryError):
    pass


class PropertyIsNotImplementedError(PyventoryError):
    pass

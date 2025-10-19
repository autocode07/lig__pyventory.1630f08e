from collections import OrderedDict

from ordered_set import OrderedSet
import attr

from pyventory.asset import Asset


__all__ = []


@attr.s
class GroupData(object):
    vars = attr.ib(default=attr.Factory(OrderedDict))
    children = attr.ib(default=attr.Factory(OrderedSet))
    hosts = attr.ib(default=attr.Factory(OrderedSet))


class Inventory(object):

    def __init__(self, hosts):
        """TODO: Implement this function"""
        pass

    def add_host(self, name, host):
        """TODO: Implement this function"""
        pass

    def add_group(self, asset):
        """TODO: Implement this function"""
        pass

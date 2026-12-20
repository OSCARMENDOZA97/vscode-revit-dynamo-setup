from typing import Tuple, Set, Iterable, List, overload
from Autodesk.Revit.DB import GuidEnum


class BackgroundProcessTaskType(GuidEnum):
    def __init__(self, guid: Guid): ...
    def op_Equality(first: BackgroundProcessTaskType, second: BackgroundProcessTaskType) -> bool: ...
    def op_Inequality(first: BackgroundProcessTaskType, second: BackgroundProcessTaskType) -> bool: ...


class BackgroundProcessTask:
    pass

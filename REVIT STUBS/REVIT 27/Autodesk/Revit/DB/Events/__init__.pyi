from typing import Tuple, Set, Iterable, List, overload
from Autodesk.Revit.DB import Document, DocumentType, ElementFilter, ElementId, ExternalResourceType, FailureProcessingResult, FailuresAccessor, ImportExportFileFormat, IPrintSetting, SynchronizeWithCentralOptions, View


class RevitAPIEventArgs:
    @property
    def IsValidObject(self) -> bool: ...
    @property
    def Cancellable(self) -> bool: ...
    def IsCancelled(self) -> bool: ...
    def Dispose(self) -> None: ...


class RevitAPIPreEventArgs(RevitAPIEventArgs):
    def Cancel(self) -> None: ...


class RevitAPIPostEventArgs(RevitAPIEventArgs):
    @property
    def Status(self) -> RevitAPIEventStatus: ...


class RevitAPISingleEventArgs(RevitAPIEventArgs):
    pass


class RevitAPIPreDocEventArgs(RevitAPIPreEventArgs):
    @property
    def Document(self) -> Document: ...


class RevitAPIPostDocEventArgs(RevitAPIPostEventArgs):
    @property
    def Document(self) -> Document: ...


class ApplicationInitializedEventArgs(RevitAPISingleEventArgs):
    pass


class DocumentClosingEventArgs(RevitAPIPreDocEventArgs):
    @property
    def DocumentId(self) -> int: ...


class DocumentClosedEventArgs(RevitAPIPostEventArgs):
    @property
    def DocumentId(self) -> int: ...


class DocumentPrintingEventArgs(RevitAPIPreDocEventArgs):
    def GetViewElementIds(self) -> List[ElementId]: ...
    def GetSettings(self) -> IPrintSetting: ...


class DocumentPrintedEventArgs(RevitAPIPostDocEventArgs):
    def GetPrintedViewElementIds(self) -> List[ElementId]: ...
    def GetFailedViewElementIds(self) -> List[ElementId]: ...


class ViewPrintingEventArgs(RevitAPIPreDocEventArgs):
    @property
    def View(self) -> View: ...
    @property
    def TotalViews(self) -> int: ...
    @property
    def Index(self) -> int: ...
    def GetSettings(self) -> IPrintSetting: ...


class ViewPrintedEventArgs(RevitAPIPostDocEventArgs):
    @property
    def View(self) -> View: ...
    @property
    def TotalViews(self) -> int: ...
    @property
    def Index(self) -> int: ...


class DocumentSavingEventArgs(RevitAPIPreDocEventArgs):
    pass


class DocumentSavedEventArgs(RevitAPIPostDocEventArgs):
    pass


class DocumentSavingAsEventArgs(RevitAPIPreDocEventArgs):
    @property
    def IsSavingAsCentralFile(self) -> bool: ...
    @property
    def PathName(self) -> str: ...


class DocumentSavedAsEventArgs(RevitAPIPostDocEventArgs):
    @property
    def IsSavingAsCentralFile(self) -> bool: ...
    @property
    def OriginalPath(self) -> str: ...


class DocumentSynchronizingWithCentralEventArgs(RevitAPIPreDocEventArgs):
    @property
    def Options(self) -> SynchronizeWithCentralOptions: ...
    @property
    def Comments(self) -> str: ...
    @property
    def Location(self) -> str: ...


class DocumentSynchronizedWithCentralEventArgs(RevitAPIPostDocEventArgs):
    pass


class RevitEventArgs:
    @property
    def Cancellable(self) -> bool: ...
    @property
    def Cancel(self) -> bool: ...
    @Cancel.setter
    def Cancel(self, value: bool) -> None: ...


class PreEventArgs(RevitEventArgs):
    pass


class PreDocEventArgs(PreEventArgs):
    @property
    def Document(self) -> Document: ...


class PostEventArgs(RevitEventArgs):
    @property
    def Status(self) -> EventStatus: ...


class PostDocEventArgs(PostEventArgs):
    @property
    def Document(self) -> Document: ...


class RevitAPIEventStatus:
    Failed = -1
    Succeeded = 0
    Cancelled = 1


class EventStatus:
    Failed = -1
    Succeeded = 0
    Cancelled = 1


class DocumentChangedEventArgs(RevitAPISingleEventArgs):
    @property
    def Operation(self) -> UndoOperation: ...
    @overload
    def GetAddedElementIds(self, filter: ElementFilter) -> ICollection: ...
    @overload
    def GetAddedElementIds(self) -> ICollection: ...
    def GetDeletedElementIds(self) -> ICollection: ...
    @overload
    def GetModifiedElementIds(self, filter: ElementFilter) -> ICollection: ...
    @overload
    def GetModifiedElementIds(self) -> ICollection: ...
    def GetDocument(self) -> Document: ...
    def GetTransactionNames(self) -> List[str]: ...


class DocumentCreatingEventArgs(RevitAPIPreEventArgs):
    @property
    def DocumentType(self) -> DocumentType: ...
    @property
    def Template(self) -> str: ...


class DocumentCreatedEventArgs(RevitAPIPostDocEventArgs):
    pass


class DocumentOpeningEventArgs(RevitAPIPreEventArgs):
    @property
    def DocumentType(self) -> DocumentType: ...
    @property
    def PathName(self) -> str: ...


class DocumentOpenedEventArgs(RevitAPIPostDocEventArgs):
    pass


class DocumentWorksharingEnabledEventArgs(RevitAPISingleEventArgs):
    def GetDocument(self) -> Document: ...


class ElementTypeDuplicatingEventArgs(RevitAPIPreDocEventArgs):
    @property
    def ElementTypeId(self) -> ElementId: ...


class ElementTypeDuplicatedEventArgs(RevitAPIPostDocEventArgs):
    @property
    def NewElementTypeId(self) -> ElementId: ...
    @property
    def NewName(self) -> str: ...
    @property
    def OriginalElementTypeId(self) -> ElementId: ...


class FailuresProcessingEventArgs(RevitAPISingleEventArgs):
    def SetProcessingResult(self, result: FailureProcessingResult) -> None: ...
    def GetProcessingResult(self) -> FailureProcessingResult: ...
    def GetFailuresAccessor(self) -> FailuresAccessor: ...


class FamilyLoadingIntoDocumentEventArgs(RevitAPIPreDocEventArgs):
    @property
    def FamilyPath(self) -> str: ...
    @property
    def FamilyName(self) -> str: ...


class FamilyLoadedIntoDocumentEventArgs(RevitAPIPostDocEventArgs):
    @property
    def NewFamilyId(self) -> ElementId: ...
    @property
    def OriginalFamilyId(self) -> ElementId: ...
    @property
    def FamilyPath(self) -> str: ...
    @property
    def FamilyName(self) -> str: ...


class FileImportingEventArgs(RevitAPIPreDocEventArgs):
    @property
    def Format(self) -> ImportExportFileFormat: ...
    @property
    def Path(self) -> str: ...


class FileImportedEventArgs(RevitAPIPostDocEventArgs):
    @property
    def ImportedInstanceId(self) -> ElementId: ...
    @property
    def Format(self) -> ImportExportFileFormat: ...
    @property
    def Path(self) -> str: ...


class FileExportingEventArgs(RevitAPIPreDocEventArgs):
    @property
    def BackgroundOperation(self) -> bool: ...
    @property
    def Format(self) -> ImportExportFileFormat: ...
    @property
    def Path(self) -> str: ...


class FileExportedEventArgs(RevitAPIPostDocEventArgs):
    @property
    def BackgroundOperation(self) -> bool: ...
    @property
    def Format(self) -> ImportExportFileFormat: ...
    @property
    def Path(self) -> str: ...


class ViewExportingEventArgs(RevitAPIPreDocEventArgs):
    @property
    def ViewId(self) -> ElementId: ...


class ViewExportedEventArgs(RevitAPIPostDocEventArgs):
    @property
    def ViewId(self) -> ElementId: ...


class ViewsExportingByContextEventArgs(RevitAPIPreDocEventArgs):
    def GetViewIds(self) -> List[ElementId]: ...


class ViewsExportedByContextEventArgs(RevitAPIPostDocEventArgs):
    def GetViewIds(self) -> List[ElementId]: ...


class LinkedResourceOpeningEventArgs(RevitAPIPreEventArgs):
    @property
    def LinkedResourcePathName(self) -> str: ...
    @property
    def ResourceType(self) -> ExternalResourceType: ...


class LinkedResourceOpenedEventArgs(RevitAPIPostDocEventArgs):
    @property
    def LinkedResourcePathName(self) -> str: ...
    @property
    def ResourceTypeId(self) -> ElementId: ...
    @property
    def ResourceType(self) -> ExternalResourceType: ...


class ProgressChangedEventArgs(RevitAPISingleEventArgs):
    @property
    def Caption(self) -> str: ...
    @property
    def UpperRange(self) -> int: ...
    @property
    def LowerRange(self) -> int: ...
    @property
    def Position(self) -> int: ...
    @property
    def Stage(self) -> ProgressStage: ...
    def Cancel(self) -> None: ...


class DocumentReloadingLatestEventArgs(RevitAPIPreDocEventArgs):
    pass


class DocumentReloadedLatestEventArgs(RevitAPIPostDocEventArgs):
    @property
    def Location(self) -> str: ...
    @Location.setter
    def Location(self, location: str) -> None: ...


class WorksharedOperationProgressChangedEventArgs(RevitAPISingleEventArgs):
    @property
    def Status(self) -> RevitAPIEventStatus: ...
    @property
    def Location(self) -> str: ...


class DocumentSaveToLocalProgressChangedEventArgs(WorksharedOperationProgressChangedEventArgs):
    @property
    def SaveToLocalFinished(self) -> bool: ...
    @property
    def TotalStreams(self) -> int: ...
    @property
    def FinishedStreams(self) -> int: ...
    @property
    def BeforeSaveToCentral(self) -> bool: ...


class DataTransferProgressChangedEventArgs(WorksharedOperationProgressChangedEventArgs):
    @property
    def TotalSize(self) -> float: ...
    @property
    def FinishedSize(self) -> float: ...
    @property
    def Speed(self) -> float: ...
    @property
    def TransferMode(self) -> DataTransferMode: ...


class DocumentReloadLatestProgressChangedEventArgs(DataTransferProgressChangedEventArgs):
    @property
    def ReloadLatestFinished(self) -> bool: ...
    @property
    def IsMerging(self) -> bool: ...
    @property
    def RetryTimes(self) -> int: ...


class DocumentSaveToCentralProgressChangedEventArgs(DataTransferProgressChangedEventArgs):
    @property
    def FailureDueToConflicts(self) -> bool: ...
    @property
    def SaveToCentralFinished(self) -> bool: ...
    @property
    def RetryTimes(self) -> int: ...


class CreateRelatedFileProgressChangedEventArgs(DataTransferProgressChangedEventArgs):
    @property
    def DownloadFinished(self) -> bool: ...
    @property
    def FullDownload(self) -> bool: ...
    @property
    def CreatingCloudSharedLocal(self) -> bool: ...


class UndoOperation:
    TransactionCommitted = 0
    TransactionRolledBack = 1
    TransactionGroupRolledBack = 2
    TransactionUndone = 3
    TransactionRedone = 4


class ProgressStage:
    Started = 0
    RangeChanged = 1
    PositionChanged = 2
    CaptionChanged = 3
    Unchanged = 4
    Finished = 5


class DataTransferMode:
    Undefined = -1
    Download = 0
    Upload = 1

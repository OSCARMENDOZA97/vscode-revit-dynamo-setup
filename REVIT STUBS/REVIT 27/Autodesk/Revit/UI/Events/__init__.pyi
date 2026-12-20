from typing import Tuple, Set, Iterable, List, overload
from Autodesk.Revit.DB import APIObject, Document, ElementId, Reference, View
from Autodesk.Revit.DB.Events import RevitAPIPostDocEventArgs, RevitAPIPreDocEventArgs, RevitAPIPreEventArgs, RevitAPISingleEventArgs, RevitEventArgs
from Autodesk.Revit.UI import ComboBoxMember, DockablePaneId, RevitCommandId, TabbedDialogExtension, ThemeType, UIApplication


class DisplayingOptionsDialogEventArgs(RevitAPIPreEventArgs):
    @property
    def PagesCount(self) -> int: ...
    def AddTab(self, newTabName: str, tabbedDialogExtension: TabbedDialogExtension) -> None: ...


class ApplicationClosingEventArgs(RevitAPIPreEventArgs):
    pass


class DialogBoxShowingEventArgs(RevitAPIPreEventArgs):
    @property
    def DialogId(self) -> str: ...
    def OverrideResult(self, resultCode: int) -> bool: ...


class MessageBoxShowingEventArgs(DialogBoxShowingEventArgs):
    @property
    def DialogType(self) -> int: ...
    @property
    def Message(self) -> str: ...


class TaskDialogShowingEventArgs(DialogBoxShowingEventArgs):
    @property
    def Message(self) -> str: ...


class DockableFrameFocusChangedEventArgs(RevitAPISingleEventArgs):
    @property
    def PaneId(self) -> DockablePaneId: ...
    @property
    def FocusGained(self) -> bool: ...


class DockableFrameVisibilityChangedEventArgs(RevitAPISingleEventArgs):
    @property
    def PaneId(self) -> DockablePaneId: ...
    @property
    def DockableFrameShown(self) -> bool: ...


class FabricationPartBrowserChangedEventArgs(RevitAPISingleEventArgs):
    @property
    def NumberOfSolutions(self) -> int: ...
    @property
    def ServiceId(self) -> int: ...
    @property
    def Operation(self) -> FabricationPartBrowserOperation: ...
    def GetFabricationPartTypeIds(self) -> ISet: ...
    def GetRequiredFabricationPartTypeIds(self) -> ISet: ...
    def GetFilteredSolutionsPartsTypeCounts(self) -> IDictionary: ...
    def GetAllSolutionsPartsTypeCounts(self) -> IDictionary: ...
    def GetCurrentSolutionPartTypeIds(self) -> ISet: ...


class FormulaEditingEventArgs(RevitAPIPreEventArgs):
    @property
    def Formula(self) -> str: ...
    @property
    def ParameterId(self) -> ElementId: ...
    @property
    def CurrentDocument(self) -> Document: ...
    def Apply(self, formula: str) -> None: ...


class IdlingEventArgs(RevitAPIPreEventArgs):
    def SetRaiseWithoutDelay(self) -> None: ...


class MacroUpdatedEventArgs(RevitAPISingleEventArgs):
    pass


class SelectionChangedEventArgs(RevitAPISingleEventArgs):
    def GetReferences(self) -> List[Reference]: ...
    def GetSelectedElements(self) -> ISet: ...
    def GetDocument(self) -> Document: ...


class ThemeChangedEventArgs(RevitAPISingleEventArgs):
    @property
    def ThemeChangedType(self) -> ThemeType: ...


class TransferringProjectStandardsEventArgs(RevitAPIPreDocEventArgs):
    @property
    def TargetDocument(self) -> Document: ...
    @property
    def SourceDocument(self) -> Document: ...
    def GetExternalItems(self) -> IDictionary: ...
    def SetExternalItems(self, externalItems: IDictionary) -> None: ...


class TransferredProjectStandardsEventArgs(RevitAPISingleEventArgs):
    @property
    def TargetDocument(self) -> Document: ...
    @property
    def SourceDocument(self) -> Document: ...
    def GetSelectedExternalItems(self) -> IDictionary: ...


class ViewActivatedEventArgs(RevitAPIPostDocEventArgs):
    @property
    def PreviousActiveView(self) -> View: ...
    @property
    def CurrentActiveView(self) -> View: ...


class ViewActivatingEventArgs(RevitAPIPreDocEventArgs):
    @property
    def CurrentActiveView(self) -> View: ...
    @property
    def NewActiveView(self) -> View: ...


class RibbonItemEventArgs:
    def __init__(self): ...
    @property
    def Application(self) -> UIApplication: ...


class ComboBoxDropDownOpenedEventArgs(RibbonItemEventArgs):
    def __init__(self): ...


class ComboBoxDropDownClosedEventArgs(RibbonItemEventArgs):
    def __init__(self): ...


class ComboBoxCurrentChangedEventArgs(RibbonItemEventArgs):
    @property
    def NewValue(self) -> ComboBoxMember: ...
    @property
    def OldValue(self) -> ComboBoxMember: ...


class TextBoxEnterPressedEventArgs(RibbonItemEventArgs):
    def __init__(self): ...


class CommandEventArgs(RevitEventArgs):
    @property
    def CommandId(self) -> RevitCommandId: ...
    @property
    def ActiveDocument(self) -> Document: ...


class BeforeExecutedEventArgs(CommandEventArgs):
    @property
    def UsingCommandData(self) -> bool: ...
    @UsingCommandData.setter
    def UsingCommandData(self, usingCommandData: bool) -> None: ...


class ExecutedEventArgs(CommandEventArgs):
    def GetJournalData(self) -> IDictionary: ...
    def SetJournalData(self, data: IDictionary) -> None: ...


class CanExecuteEventArgs(CommandEventArgs):
    @property
    def IsChecked(self) -> bool: ...
    @IsChecked.setter
    def IsChecked(self, isChecked: bool) -> None: ...
    @property
    def CanExecute(self) -> bool: ...
    @CanExecute.setter
    def CanExecute(self, canExecute: bool) -> None: ...
    def GetSelectedCategoryIds(self) -> ICollection: ...


class FabricationPartBrowserOperation:
    UnknownOperation = -1
    ShowBrowser = 0
    HideBrowser = 1
    ShowService = 2
    StartRoutingSolutionMode = 3
    CreatedRoutingSolutions = 4
    RoutingSolutionChanged = 5
    FinishRoutingSolutionMode = 6
    StartMPRoutingMode = 7
    FinishMPRoutingMode = 8
    StartServiceSwapOutMode = 9
    FinishServiceSwapOutMode = 10
    UpdateServiceSwapOutPartTypes = 11
    UpdateServiceSwapOutSizes = 12
    StartSizeSwapOutMode = 13
    FinishSizeSwapOutMode = 14
    SwitchToInlineFittingsTab = 15
    DisplayPartBrowserForCurrentViewport = 16


class DialogBoxData(APIObject):
    @property
    def HelpId(self) -> int: ...
    def OverrideResult(self, result: int) -> bool: ...


class MessageBoxData(DialogBoxData):
    @property
    def DialogType(self) -> int: ...
    @property
    def Message(self) -> str: ...

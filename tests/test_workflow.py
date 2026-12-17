"""Check the source without needing a Mac or a personal Shortcuts library."""

import plistlib
import unittest
from pathlib import Path

SOURCE = Path("PDF to Keynote.plist")
WORKFLOW = plistlib.loads(SOURCE.read_bytes())
ACTIONS = WORKFLOW["WFWorkflowActions"]
CREATE, SPLIT, LOOP, INSERT, END = [a["WFWorkflowActionParameters"] for a in ACTIONS]


class WorkflowTests(unittest.TestCase):
    def test_source(self) -> None:
        """Keep the editable XML canonical and round-trip it as a binary shortcut."""
        self.assertEqual(SOURCE.read_bytes(), plistlib.dumps(WORKFLOW, sort_keys=False))
        binary = plistlib.dumps(WORKFLOW, fmt=plistlib.FMT_BINARY)
        self.assertEqual(plistlib.loads(binary), WORKFLOW)
        self.assertEqual(WORKFLOW["WFWorkflowName"], SOURCE.stem)

    def test_actions(self) -> None:
        """An unexpected action could send a user's PDF outside Keynote."""
        self.assertEqual(
            [a["WFWorkflowActionIdentifier"] for a in ACTIONS],
            [
                "is.workflow.actions.runapplescript",
                "is.workflow.actions.splitpdf",
                "is.workflow.actions.repeat.each",
                "is.workflow.actions.runapplescript",
                "is.workflow.actions.repeat.each",
            ],
        )

    def test_input(self) -> None:
        """Launching manually must still offer a file picker."""
        self.assertEqual(WORKFLOW["WFQuickActionSurfaces"], ["Finder"])
        self.assertIn("ActionExtension", WORKFLOW["WFWorkflowTypes"])
        self.assertIn("QuickActions", WORKFLOW["WFWorkflowTypes"])
        self.assertEqual(
            WORKFLOW["WFWorkflowInputContentItemClasses"], ["WFPDFContentItem"]
        )
        self.assertTrue(WORKFLOW["WFWorkflowHasShortcutInputVariables"])
        prompt = WORKFLOW["WFWorkflowNoInputBehavior"]
        self.assertEqual(prompt["Name"], "WFWorkflowNoInputBehaviorAskForInput")
        self.assertEqual(prompt["Parameters"]["ItemClass"], "WFGenericFileContentItem")
        self.assertEqual(SPLIT["WFInput"]["Value"], {"Type": "ExtensionInput"})

    def test_page_loop(self) -> None:
        """A broken magic variable could insert the entire PDF on every slide."""
        self.assertEqual(LOOP["WFInput"]["Value"]["OutputUUID"], SPLIT["UUID"])
        self.assertEqual(LOOP["WFInput"]["Value"]["Type"], "ActionOutput")
        self.assertEqual(LOOP["GroupingIdentifier"], END["GroupingIdentifier"])
        self.assertEqual([LOOP["WFControlFlowMode"], END["WFControlFlowMode"]], [0, 2])
        self.assertEqual(
            INSERT["Input"]["Value"],
            {"Type": "Variable", "VariableName": "Repeat Item"},
        )

    def test_slide_geometry(self) -> None:
        """Keep the inserted page aligned with the entire 4:3 canvas."""
        self.assertIn("width:2048, height:1536", CREATE["Script"])
        self.assertIn('slide layout "Blank"', CREATE["Script"])
        for command in (
            "make new slide",
            "make new image with properties {file:input}",
            "set width to 2048",
            "set height to 1536",
            "set position to {0, 0}",
        ):
            self.assertIn(command, INSERT["Script"])

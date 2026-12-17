"""Generate the two actions for the public iPhone shortcut."""
from pathlib import Path
import plistlib
import sys
import uuid

def action(name, **settings):
    return {"WFWorkflowActionIdentifier": f"is.workflow.actions.{name}",
            "WFWorkflowActionParameters": {"UUID": str(uuid.uuid4()).upper(), **settings}}

address = action("url", WFURLActionURL="https://www.instagram.com/direct/inbox/")
open_link = action("openurl", WFInput={
    "WFSerializationType": "WFTextTokenAttachment",
    "Value": {"Type": "ActionOutput", "OutputName": "URL",
              "OutputUUID": address["WFWorkflowActionParameters"]["UUID"]}})
workflow = {
    "WFWorkflowName": "Direct",
    "WFWorkflowIcon": {"WFWorkflowIconStartColor": 255, "WFWorkflowIconGlyphNumber": 61440},
    "WFWorkflowTypes": [], "WFWorkflowInputContentItemClasses": [],
    "WFWorkflowOutputContentItemClasses": [],
    "WFWorkflowActions": [address, open_link]
}
Path(sys.argv[1]).write_bytes(plistlib.dumps(workflow, fmt=plistlib.FMT_BINARY))

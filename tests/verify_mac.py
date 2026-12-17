"""Compare a locally signed release with its source. Shortcuts checks trust on import."""

import plistlib
import subprocess
import sys
import tempfile
from pathlib import Path


def verify(package: Path, work: Path) -> None:
    # The signed Apple Encrypted Archive carries its leaf certificate in the header.
    data = package.read_bytes()
    if data[:4] != b"AEA1":
        raise ValueError("Expected a signed .shortcut file")
    size = int.from_bytes(data[8:12], "little")
    certificate = plistlib.loads(data[12 : 12 + size])["SigningCertificateChain"][0]
    public_key = work / "public.pem"
    public_key.write_bytes(
        subprocess.check_output(
            ["/usr/bin/openssl", "x509", "-inform", "DER", "-noout", "-pubkey"],
            input=certificate,
        )
    )
    archive = work / "payload.aar"
    subprocess.run(
        [
            "/usr/bin/aea",
            "decrypt",
            "-i",
            package,
            "-o",
            archive,
            "-sign-pub",
            public_key,
        ],
        check=True,
    )
    subprocess.run(["/usr/bin/aa", "extract", "-i", archive, "-d", work], check=True)
    actual = plistlib.loads((work / "Shortcut.wflow").read_bytes())
    expected = plistlib.loads(Path("PDF to Keynote.plist").read_bytes())
    # Shortcuts supplies client metadata, derives the name from the filename
    # and can add empty serialized parameters to the file picker.
    expected.pop("WFWorkflowName")
    prompt = actual["WFWorkflowNoInputBehavior"]["Parameters"]
    if prompt.get("SerializedParameters") == {}:
        del prompt["SerializedParameters"]
    for key, value in expected.items():
        if actual.get(key) != value:
            raise ValueError(f"Signed workflow differs in {key}")
    for index, action in enumerate(actual["WFWorkflowActions"]):
        if action["WFWorkflowActionIdentifier"] == "is.workflow.actions.runapplescript":
            script = action["WFWorkflowActionParameters"]["Script"]
            subprocess.run(
                ["/usr/bin/osacompile", "-o", work / f"{index}.scpt", "-e", script],
                check=True,
            )
    print("Verified signed workflow and compiled both AppleScript actions.")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        verify(Path(sys.argv[1]), Path(folder))

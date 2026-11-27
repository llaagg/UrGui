from pathlib import Path

from pythonnet import load

load("coreclr")

import clr

dll_path = (
    Path(__file__).resolve().parents[3]
    / "lib/dotnet/UrGui.Lib.Net/bin/Debug/net10.0/UrGui.Lib.Net.dll"
)
if not dll_path.is_file():
    raise FileNotFoundError(f".NET library not found: {dll_path}")

clr.AddReference(str(dll_path))

from UrGui.Lib import RenderDataRequest, Renderer

__all__ = ["RenderDataRequest", "Renderer"]

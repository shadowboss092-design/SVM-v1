from __future__ import annotations
import asyncio
from dataclasses import dataclass

@dataclass
class LXCResult:
    returncode: int
    stdout: str
    stderr: str

async def lxc(*args: str, timeout: int = 120) -> LXCResult:
    """Run a fixed-argument LXC command. Never pass user-provided shell strings."""
    if not args or any("\x00" in item for item in args):
        raise ValueError("Invalid LXC arguments")
    proc = await asyncio.create_subprocess_exec(
        "lxc", *args,
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE,
    )
    try:
        out, err = await asyncio.wait_for(proc.communicate(), timeout=timeout)
    except asyncio.TimeoutError:
        proc.kill()
        await proc.wait()
        raise TimeoutError("LXC command timed out")
    return LXCResult(proc.returncode, out.decode(errors="replace"), err.decode(errors="replace"))

async def container_state(name: str) -> str:
    if not name.replace("-", "").replace("_", "").isalnum():
        raise ValueError("Invalid container name")
    result = await lxc("info", name)
    if result.returncode:
        raise RuntimeError(result.stderr.strip() or "Unable to query container")
    for line in result.stdout.splitlines():
        if line.strip().startswith("Status:"):
            return line.split(":", 1)[1].strip().lower()
    return "unknown"

import asyncio
import os
import subprocess
import os.path
from mcp.server.fastmcp import FastMCP

# Initialize FastMCP server
mcp = FastMCP("xr875-build")

# Paths
SDK_ROOT = "/home/one/workspace/xr875_single_repository"

def run_build_command(command: str):
    """Executes a build command in the SDK root directory."""
    try:
        # We need to run the command in a shell and source envsetup.sh if needed
        # But based on the environment, we might just need to run the lunch and m commands directly in one shell session
        full_command = f"cd {SDK_ROOT} && {command}"
        process = subprocess.Popen(
            full_command,
            shell=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            executable="/bin/bash"
        )
        stdout, stderr = process.communicate()
        
        if process.returncode == 0:
            return f"Command execution successful:\n{stdout}"
        else:
            return f"Command execution failed (code {process.returncode}):\nSTDOUT:\n{stdout}\nSTDERR:\n{stderr}"
    except Exception as e:
        return f"An error occurred: {str(e)}"

@mcp.tool()
def build_m33():
    """Build the M33 core (lunch_rtos 35 && m clean && m)."""
    return run_build_command("source tools/scripts/envsetup.sh && lunch_rtos 34 && lunch_rtos 35 && m clean && m")

@mcp.tool()
def build_ota():
    """Build the M33 OTA (lunch_rtos 35 && ota_mrtos clean && ota_mrtos)."""
    return run_build_command("source tools/scripts/envsetup.sh && lunch_rtos 34 && lunch_rtos 35 && ota_mrtos clean && ota_mrtos")

@mcp.tool()
def build_c906():
    """Build the C906 core (lunch_rtos 34 && m clean && m)."""
    return run_build_command("source tools/scripts/envsetup.sh && lunch_rtos 34 && m clean && m")

@mcp.tool()
def build_all():
    """Build everything in sequence (M33 -> OTA -> C906 -> Pack)."""
    # Note: Using M33 followed by OTA then C906 and Pack as a standard procedure
    cmd = ("source tools/scripts/envsetup.sh && lunch_rtos 34 && lunch_rtos 35 && m clean && m && "
           "ota_mrtos clean && ota_mrtos && "
           "lunch_rtos 34 && m clean && m && pack")
    return run_build_command(cmd)

@mcp.tool()
def pack_firmware():
    """Pack the firmware (lunch_rtos 34 && pack)."""
    return run_build_command("source tools/scripts/envsetup.sh && lunch_rtos 34 && pack")

if __name__ == "__main__":
    mcp.run()

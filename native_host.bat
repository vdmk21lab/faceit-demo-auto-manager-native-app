@echo off
REM Dev launcher invoked by Chrome when the extension sends a native message.
REM Chrome reads the path to this .bat from the registered host manifest
REM (com.faceit.demomanager{,.dev}.json) and runs it with stdin/stdout
REM bound to the message channel — never echo anything to stdout from here,
REM that would corrupt the protocol.
REM
REM TESTING THE VERSION-MISMATCH WARNING:
REM   Uncomment the line below to make the host advertise an older version
REM   than version.py reports. The extension popup will then show its
REM   "Windows app update available" warning with the diff from NATIVE_RELEASES.
REM set FACEIT_DEMO_FAKE_VERSION=1.0.0

set SCRIPT_DIR=%~dp0

if exist "%SCRIPT_DIR%.venv\Scripts\python.exe" (
    "%SCRIPT_DIR%.venv\Scripts\python.exe" "%SCRIPT_DIR%native_host.py"
) else (
    python "%SCRIPT_DIR%native_host.py"
)

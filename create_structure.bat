@echo off

REM Root directory
@REM set ROOT=distributed_kv_store_with_replication
set ROOT=.

REM Create directories if they do not exist
call :create_folder "%ROOT%"
call :create_folder "%ROOT%\config"
call :create_folder "%ROOT%\distributed_kv_store"
call :create_folder "%ROOT%\docs"
call :create_folder "%ROOT%\examples"
call :create_folder "%ROOT%\logs"
call :create_folder "%ROOT%\tests"

REM Create files only if they do not exist
REM Python source files (with header)
call :create_py_file "%ROOT%\setup.py"

call :create_py_file "%ROOT%\config\__init__.py"
call :create_py_file "%ROOT%\config\config.py"

call :create_py_file "%ROOT%\distributed_kv_store\__init__.py"
call :create_py_file "%ROOT%\distributed_kv_store\node.py"
call :create_py_file "%ROOT%\distributed_kv_store\runtime.py"
call :create_py_file "%ROOT%\distributed_kv_store\kv_store.py"
call :create_py_file "%ROOT%\distributed_kv_store\replication.py"
call :create_py_file "%ROOT%\distributed_kv_store\leader_election.py"
call :create_py_file "%ROOT%\distributed_kv_store\networking.py"
call :create_py_file "%ROOT%\distributed_kv_store\utils.py"
call :create_py_file "%ROOT%\distributed_kv_store\logger.py"

call :create_py_file "%ROOT%\examples\simple_put_get.py"
call :create_py_file "%ROOT%\examples\simulate_failure.py"

call :create_py_file "%ROOT%\tests\__init__.py"
call :create_py_file "%ROOT%\tests\test_kv_store.py"
call :create_py_file "%ROOT%\tests\test_replication.py"
call :create_py_file "%ROOT%\tests\test_leader_election.py"
call :create_py_file "%ROOT%\tests\test_networking.py"
call :create_py_file "%ROOT%\tests\test_utils.py"

REM Non-Python files (empty)
call :create_file "%ROOT%\logs\kv_store.log"

call :create_file "%ROOT%\requirements.txt"
call :create_file "%ROOT%\README.md"
call :create_file "%ROOT%\LICENSE"

echo Folder structure created (existing files and folders were preserved).
goto :eof

REM -------------------------------------------
REM Create folders if does not exist
REM -------------------------------------------

:create_folder
if not exist "%~1" (
    mkdir "%~1"
)

REM -------------------------------------------
REM Create empty file if it does not exist
REM -------------------------------------------

:create_file
if not exist "%~1" (
    type nul > "%~1"
)

exit /b

REM -------------------------------------------
REM Create python file with GPL header
REM -------------------------------------------
:create_py_file
if exist "%~1" exit /b

set FILEPATH=%~1
set FILENAME=%~n1

(
echo # --------------------------------------------------
echo # -*- Python -*- Compatibility Header
echo #
echo # Copyright ^(C^) 2023 Developer Jarvis ^(Pen Name^)
echo #
echo # This file is part of the Distributed KV Store with Replication Library. This library is free
echo # software; you can redistribute it and/or modify it under the
echo # terms of the GNU General Public License as published by the
echo # Free Software Foundation; either version 3, or ^(at your option^)
echo # any later version.
echo #
echo # This program is distributed in the hope that it will be useful,
echo # but WITHOUT ANY WARRANTY; without even the implied warranty of
echo # MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
echo # GNU General Public License for more details.
echo #
echo # You should have received a copy of the GNU General Public License
echo # along with this program. If not, see ^<https://www.gnu.org/licenses/^>.
echo #
echo # SPDX-License-Identifier: GPL-3.0-or-later
echo #
echo # Distributed KV Store with Replication - Multiple nodes storing data with leader election
echo #                   Skills: networking, distributed algorithms ^(Raft-lite^) concurrency
echo #
echo # Author: Developer Jarvis ^(Pen Name^)
echo # Contact: https://github.com/DeveloperJarvis
echo #
echo # --------------------------------------------------
echo.
echo # --------------------------------------------------
echo # %FILENAME%% MODULE
echo # --------------------------------------------------
echo.
echo # --------------------------------------------------
echo # imports
echo # --------------------------------------------------
echo.
) > "%FILEPATH%"

exit /b
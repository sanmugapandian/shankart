@echo off
title Online Shopping Management System - Compilation Script
echo ===================================================
echo   COMPILING ONLINE SHOPPING MANAGEMENT SYSTEM
echo ===================================================
echo.

set MAVEN_CMD=mvn
where mvn >nul 2>&1
if %errorlevel% neq 0 (
    if exist "%USERPROFILE%\.vscode\extensions\oracle.oracle-java-26.0.2\nbcode\java\maven\bin\mvn.cmd" (
        set "MAVEN_CMD=%USERPROFILE%\.vscode\extensions\oracle.oracle-java-26.0.2\nbcode\java\maven\bin\mvn.cmd"
    ) else if exist "%USERPROFILE%\.m2\wrapper\dists\apache-maven-3.9.6\0f95e7798d182e3371f3fee6d8202d3a56e6d71dfd3a2402139882ef2fbe7476\apache-maven-3.9.6\bin\mvn.cmd" (
        set "MAVEN_CMD=%USERPROFILE%\.m2\wrapper\dists\apache-maven-3.9.6\0f95e7798d182e3371f3fee6d8202d3a56e6d71dfd3a2402139882ef2fbe7476\apache-maven-3.9.6\bin\mvn.cmd"
    ) else if exist "mvnw.cmd" (
        set MAVEN_CMD=mvnw.cmd
    )
)

call "%MAVEN_CMD%" compile
if %errorlevel% equ 0 (
    echo [SUCCESS] Java Compilation Successful! Classes compiled into target/classes/
) else (
    echo [ERROR] Compilation failed. Please check Java errors above.
)
pause

@echo off
echo ==========================================
echo   ShanKart - Java Spring Boot Startup
echo ==========================================
echo.

REM Check if Java is installed
java -version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Java is NOT installed!
    echo Please install Java 17 or higher from https://adoptium.net/
    pause
    exit /b 1
)

echo [OK] Java is installed.

set MAVEN_CMD=mvn
where mvn >nul 2>&1
if %errorlevel% neq 0 (
    if exist "%USERPROFILE%\.vscode\extensions\oracle.oracle-java-26.0.2\nbcode\java\maven\bin\mvn.cmd" (
        set "MAVEN_CMD=%USERPROFILE%\.vscode\extensions\oracle.oracle-java-26.0.2\nbcode\java\maven\bin\mvn.cmd"
    ) else if exist "%USERPROFILE%\.m2\wrapper\dists\apache-maven-3.9.6\0f95e7798d182e3371f3fee6d8202d3a56e6d71dfd3a2402139882ef2fbe7476\apache-maven-3.9.6\bin\mvn.cmd" (
        set "MAVEN_CMD=%USERPROFILE%\.m2\wrapper\dists\apache-maven-3.9.6\0f95e7798d182e3371f3fee6d8202d3a56e6d71dfd3a2402139882ef2fbe7476\apache-maven-3.9.6\bin\mvn.cmd"
    ) else if exist "mvnw.cmd" (
        set MAVEN_CMD=mvnw.cmd
    ) else (
        echo [ERROR] Maven not found in PATH!
        echo Please install Maven or add it to PATH.
        pause
        exit /b 1
    )
)

echo [OK] Maven located (%MAVEN_CMD%).
echo.
echo Starting ShanKart application...
echo App will be available at: http://localhost:5000
echo Admin Panel:              http://localhost:5000/admin/login
echo Admin Credentials:        admin@shankart.com / admin123
echo H2 Console:               http://localhost:5000/h2-console
echo.
echo Press Ctrl+C to stop the server.
echo.

call %MAVEN_CMD% spring-boot:run

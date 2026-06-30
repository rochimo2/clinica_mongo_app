@echo off
REM =====================================================================
REM backup_tpi.bat
REM TP Integrador - Bases de Datos II - Parte 2 / Bloque 2
REM Alternativa en .bat al script backup_tpi.ps1
REM =====================================================================

REM 1) Armado de la fecha actual en formato AAAA-MM-DD_HH-MM-SS (independiente de la config regional)
for /f "tokens=2 delims==" %%I in ('wmic os get localdatetime /value') do set dt=%%I
set FECHA=%dt:~0,4%-%dt:~4,2%-%dt:~6,2%_%dt:~8,2%-%dt:~10,2%-%dt:~12,2%

REM 2) Carpeta base de resguardos (ruta relativa) + subcarpeta con la fecha
set CARPETA_BASE=.\resguardos_tpi
set CARPETA_DESTINO=%CARPETA_BASE%\%FECHA%

if not exist "%CARPETA_DESTINO%" mkdir "%CARPETA_DESTINO%"

echo Iniciando backup de la base 'centro_medico'...
echo Destino: %CARPETA_DESTINO%

REM 3) Cadena de conexion a Atlas (usuario de solo lectura, alcanza para mongodump)
set URI=mongodb+srv://read_only:usuariosololectura@centromedico.wnigonu.mongodb.net/centro_medico

REM 4) Ejecucion de mongodump
mongodump --uri="%URI%" --out="%CARPETA_DESTINO%"

if %ERRORLEVEL%==0 (
    echo Backup completado con exito en: %CARPETA_DESTINO%
) else (
    echo ERROR: el backup no se completo correctamente.
)

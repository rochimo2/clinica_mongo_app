# =====================================================================
# backup_tpi.ps1
# TP Integrador - Bases de Datos II - Parte 2 / Bloque 2
# Script de respaldo (backup) de la base de datos "centro_medico"
# alojada en el cluster de MongoDB Atlas, usando mongodump.
# =====================================================================

# 1) Carpeta raíz de resguardos (ruta relativa al lugar donde se ejecuta el script)
$carpetaBase = ".\resguardos_tpi"

# 2) Subcarpeta con la fecha actual (formato: yyyy-MM-dd_HH-mm-ss)
$fecha = Get-Date -Format "yyyy-MM-dd_HH-mm-ss"
$carpetaDestino = Join-Path $carpetaBase $fecha

# 3) Crear las carpetas si no existen
New-Item -ItemType Directory -Path $carpetaDestino -Force | Out-Null

Write-Host "Iniciando backup de la base 'centro_medico'..."
Write-Host "Destino: $carpetaDestino"

# 4) Cadena de conexión a Atlas (usuario de solo lectura, suficiente para mongodump)
#    Reemplazar usuario/contraseña/cluster por los propios si difieren.
$uri = "mongodb+srv://read_only:usuariosololectura@centromedico.wnigonu.mongodb.net/centro_medico"

# 5) Ejecución de mongodump apuntando a la carpeta con fecha
mongodump --uri="$uri" --out="$carpetaDestino"

# 6) Verificación de resultado
if ($LASTEXITCODE -eq 0) {
    Write-Host "Backup completado con éxito en: $carpetaDestino"
} else {
    Write-Host "ERROR: el backup no se completó correctamente (código $LASTEXITCODE)."
}

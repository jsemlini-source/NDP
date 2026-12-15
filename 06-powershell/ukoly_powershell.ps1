# Nástroje pro digitální produktivitu - Kapitola 6: PowerShell
# Autor: Filip Reichl

# 1. Základní inventarizace počítače a operačního systému
Write-Host "=== 1. Inventarizace systému ===" -ForegroundColor Cyan
Get-ComputerInfo | Select-Object CsName, WindowsProductName, WindowsVersion, OsArchitecture, CsTotalPhysicalMemory

# 2. Výpis běžících služeb (prvních 10 seřazených podle názvu)
Write-Host "`n=== 2. Kontrola běžících služeb ===" -ForegroundColor Cyan
Get-Service | Where-Object { $_.Status -eq "Running" } | Sort-Object DisplayName | Select-Object -First 10 Name, DisplayName, Status

# 3. Bezpečný náhled úklidu dočasných souborů starších než 7 dní (parametr -WhatIf nic nesmaže)
Write-Host "`n=== 3. Náhled úklidu TEMP složky ===" -ForegroundColor Cyan
$limit = (Get-Date).AddDays(-7)
Get-ChildItem -Path $env:TEMP -File -ErrorAction SilentlyContinue |
    Where-Object { $_.LastWriteTime -lt $limit } |
    Remove-Item -WhatIf

# 4. Zpracování CSV souboru (načtení, filtrace a výpočet souhrnu)
Write-Host "`n=== 4. Zpracování CSV dat ===" -ForegroundColor Cyan
$csvCesta = "..\03-analyza-dat-python\Latence.csv"
if (Test-Path $csvCesta) {
    $data = Import-Csv -Path $csvCesta -Delimiter ";"
    Write-Host "Počet načtených řádků z Latence.csv: $($data.Count)"
    $data | Group-Object endpoint | Select-Object Name, Count
} else {
    Write-Host "Soubor $csvCesta nebyl v relativní cestě nalezen."
}

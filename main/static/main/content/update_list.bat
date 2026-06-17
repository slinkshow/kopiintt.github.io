@echo off
setlocal EnableDelayedExpansion

(
echo [
set "first=1"
REM Используем PowerShell для умной сортировки по числам внутри имени
for /f "delims=" %%a in ('powershell -NoProfile -Command "Get-ChildItem -Filter 'article_*.md' | Sort-Object { [int]($_.Name -replace '\D','') } | Select-Object -ExpandProperty Name"') do (
    if !first!==0 (
        echo   !prev!,
    )
    set "prev="%%a""
    set "first=0"
)
if defined prev echo   !prev!
echo ]
) > articles_list.json
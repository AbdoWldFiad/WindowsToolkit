
$Root = $PSScriptRoot

$Python = Get-Command py.exe -ErrorAction Stop

$Action = New-ScheduledTaskAction `
    -Execute $Python.Source `
    -Argument "`"$Root\toolkit.py`" start" `
    -WorkingDirectory $Root

$Trigger = New-ScheduledTaskTrigger -AtLogOn

$Settings = New-ScheduledTaskSettingsSet `
    -StartWhenAvailable `
    -ExecutionTimeLimit ([TimeSpan]::Zero)

$Principal = New-ScheduledTaskPrincipal `
    -UserId "$env:USERDOMAIN\$env:USERNAME" `
    -LogonType Interactive `
    -RunLevel Limited

Register-ScheduledTask `
    -TaskName "WindowsToolkit" `
    -Action $Action `
    -Trigger $Trigger `
    -Settings $Settings `
    -Principal $Principal `
    -Force

Write-Host "Windows Toolkit  startup installed."

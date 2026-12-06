param(
    [Parameter(Mandatory = $true)][string]$Source,
    [Parameter(Mandatory = $true)][string]$Out,
    [int]$Width = 1600,
    [int]$Height = 900
)

$ErrorActionPreference = 'Stop'
New-Item -ItemType Directory -Force -Path $Out | Out-Null

$app = New-Object -ComObject KWPP.Application
try {
    $app.Visible = $true
    $pres = $app.Presentations.Open($Source)
    try {
        $pres.Export($Out, 'PNG', $Width, $Height)
    }
    finally {
        $pres.Close()
    }
}
finally {
    $app.Quit()
}

Get-ChildItem -Path $Out -Filter *.PNG | ForEach-Object { $_.FullName }

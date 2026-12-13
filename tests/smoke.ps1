$ErrorActionPreference = 'Stop'
$required = @('index.html','generator.html','README.md','js/config.js','js/cache.js','js/github-api.js','js/widgets.js','js/app.js','js/generator.js','css/base.css','css/themes.css','css/widgets.css','css/generator.css','docs/DEVELOPMENT.md')
foreach ($file in $required) { if (-not (Test-Path $file)) { throw "Missing required file: $file" } }
$checks = @(
  @{ Path='js/config.js'; Text='URLSearchParams' },
  @{ Path='js/github-api.js'; Text='releases/latest' },
  @{ Path='js/cache.js'; Text='localStorage' },
  @{ Path='js/widgets.js'; Text='renderDashboard' },
  @{ Path='generator.html'; Text='copy-button' }
)
foreach ($check in $checks) { if (-not (Select-String -Path $check.Path -Pattern $check.Text -SimpleMatch)) { throw "Missing marker '$($check.Text)' in $($check.Path)" } }
if (-not (Test-Path 'scripts/render-status-card.py')) { throw 'Missing status-card generator' }
if (-not (Select-String -Path '.github/workflows/update-data.yml' -Pattern 'render-status-card.py' -SimpleMatch)) { throw 'Workflow does not generate status.svg' }
if (-not (Select-String -Path 'scripts/update-data.py' -Pattern 'discover_repo_names' -SimpleMatch)) { throw 'Snapshot generator does not discover repositories' }
if (-not (Select-String -Path 'js/app.js' -Pattern 'discoverRepositories' -SimpleMatch)) { throw 'Dashboard does not discover repositories' }
Write-Output "HOS PULSE smoke checks passed: $($required.Count) required files and $($checks.Count) source markers."

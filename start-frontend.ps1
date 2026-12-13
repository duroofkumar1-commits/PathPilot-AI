$ErrorActionPreference = "Stop"
Set-Location "$PSScriptRoot\frontend"
if (-not (Get-Command node -ErrorAction SilentlyContinue)) { throw "Node.js 20.19+ (or 22.12+) is required." }
if (-not (Test-Path "node_modules")) { npm install }
npm run dev

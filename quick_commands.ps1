# Quick PowerShell Commands for WhatsApp Chat Analysis

# Open latest HTML report
function Open-LatestReport {
    $latest = Get-ChildItem real_data/reports/*.html | Sort-Object LastWriteTime -Descending | Select-Object -First 1
    if ($latest) {
        Write-Host "✓ Opening: $($latest.Name)" -ForegroundColor Green
        Start-Process $latest.FullName
    } else {
        Write-Host "✗ No reports found" -ForegroundColor Red
    }
}

# Analyze a chat file
function Analyze-Chat {
    param([string]$ChatFile)
    
    if (-not (Test-Path $ChatFile)) {
        Write-Host "✗ File not found: $ChatFile" -ForegroundColor Red
        return
    }
    
    Write-Host "📊 Analyzing: $ChatFile" -ForegroundColor Cyan
    python parse_export.py $ChatFile
    Write-Host ""
    Write-Host "✓ Analysis complete!" -ForegroundColor Green
    Write-Host "Opening report..." -ForegroundColor Cyan
    Start-Sleep -Seconds 1
    Open-LatestReport
}

# List all reports
function List-Reports {
    Write-Host "📄 Available Reports:" -ForegroundColor Cyan
    Get-ChildItem real_data/reports/*.html | Sort-Object LastWriteTime -Descending | ForEach-Object {
        Write-Host "  • $($_.Name) - $($_.LastWriteTime.ToString('yyyy-MM-dd HH:mm'))"
    }
}

# Analyze all txt files in real_data
function Analyze-All {
    $files = Get-ChildItem real_data/*.txt
    if ($files.Count -eq 0) {
        Write-Host "✗ No .txt files found in real_data/" -ForegroundColor Red
        return
    }
    
    Write-Host "Found $($files.Count) chat export(s)" -ForegroundColor Green
    Write-Host ""
    
    foreach ($file in $files) {
        Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Cyan
        Write-Host "Analyzing: $($file.Name)" -ForegroundColor Yellow
        Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Cyan
        python parse_export.py $file.FullName
        Write-Host ""
    }
    
    Write-Host "✓ All chats analyzed!" -ForegroundColor Green
}

# Show help
function Show-Help {
    Write-Host ""
    Write-Host "════════════════════════════════════════════════════════" -ForegroundColor Cyan
    Write-Host "  WhatsApp Chat Export Analyzer - Quick Commands" -ForegroundColor Green
    Write-Host "════════════════════════════════════════════════════════" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Available Commands:" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "  Analyze-Chat 'chat.txt'" -ForegroundColor White
    Write-Host "    Analyze a specific chat export file" -ForegroundColor Gray
    Write-Host ""
    Write-Host "  Open-LatestReport" -ForegroundColor White
    Write-Host "    Open the most recent HTML report in browser" -ForegroundColor Gray
    Write-Host ""
    Write-Host "  List-Reports" -ForegroundColor White
    Write-Host "    Show all generated reports" -ForegroundColor Gray
    Write-Host ""
    Write-Host "  Analyze-All" -ForegroundColor White
    Write-Host "    Analyze all .txt files in real_data/" -ForegroundColor Gray
    Write-Host ""
    Write-Host "Examples:" -ForegroundColor Yellow
    Write-Host "  Analyze-Chat 'real_data/chat.txt'" -ForegroundColor White
    Write-Host "  Analyze-Chat 'exported_chat.txt'" -ForegroundColor White
    Write-Host ""
    Write-Host "════════════════════════════════════════════════════════" -ForegroundColor Cyan
    Write-Host ""
}

# Display welcome message
Write-Host ""
Write-Host "════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "  WhatsApp Chat Export Analyzer Loaded!" -ForegroundColor Green
Write-Host "════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host ""
Write-Host "Type 'Show-Help' to see available commands" -ForegroundColor Yellow
Write-Host ""
Write-Host "Quick start:" -ForegroundColor Cyan
Write-Host "  Analyze-Chat 'path/to/chat.txt'" -ForegroundColor White
Write-Host "  Open-LatestReport" -ForegroundColor White
Write-Host ""

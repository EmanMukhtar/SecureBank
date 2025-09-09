# PowerShell script to remove ALL CSS comments from the HTML file

# Read the file content
$content = Get-Content -Path "01-136212-057-10544098535-06062023-092056pm/LOAN_PRED (1).html" -Raw -Encoding UTF8

Write-Host "Original file size: $($content.Length) characters"

# Remove ALL CSS comments completely
# This regex matches /* followed by any characters (including newlines) until */
$content = $content -replace '/\*[\s\S]*?\*/', ''

# Remove any remaining /* that might be left
$content = $content -replace '/\*.*', ''

# Remove any standalone /* lines
$content = $content -replace '^\s*/\*\s*$', ''

# Clean up extra whitespace and empty lines
$content = $content -replace '\n\s*\n\s*\n', "`n`n"
$content = $content -replace '\n\s*\n\s*\n', "`n`n"

Write-Host "After removing ALL comments: $($content.Length) characters"

# Write the cleaned content back
$content | Out-File -FilePath "01-136212-057-10544098535-06062023-092056pm/LOAN_PRED (1)_no_comments.html" -Encoding UTF8

Write-Host "Completely cleaned HTML file saved as 'LOAN_PRED (1)_no_comments.html'"
Write-Host "ALL CSS comments have been removed successfully!"

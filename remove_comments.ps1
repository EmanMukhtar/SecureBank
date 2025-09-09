# PowerShell script to remove all CSS comments from the HTML file

# Read the file content
$content = Get-Content -Path "01-136212-057-10544098535-06062023-092056pm/LOAN_PRED (1).html" -Raw -Encoding UTF8

Write-Host "Original file size: $($content.Length) characters"

# Remove all CSS comments (/* ... */)
# This regex matches /* followed by any characters until */
$content = $content -replace '/\*.*?\*/', ''

# Remove any standalone /* that don't have matching */
$content = $content -replace '^\s*/\*\s*$', ''

# Clean up extra whitespace
$content = $content -replace '\n\s*\n\s*\n', "`n`n"

Write-Host "After removing comments: $($content.Length) characters"

# Write the cleaned content back
$content | Out-File -FilePath "01-136212-057-10544098535-06062023-092056pm/LOAN_PRED (1)_clean.html" -Encoding UTF8

Write-Host "Cleaned HTML file saved as 'LOAN_PRED (1)_clean.html'"
Write-Host "All CSS comments have been removed successfully!"


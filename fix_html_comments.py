#!/usr/bin/env python3
"""
Script to fix unclosed CSS comments in the LOAN_PRED HTML file
"""

import re

def fix_html_comments():
    # Read the HTML file
    with open('01-136212-057-10544098535-06062023-092056pm/LOAN_PRED (1).html', 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Find all unclosed CSS comments (/* without matching */)
    # This regex finds /* that don't have a matching */ before the next /* or end of file
    pattern = r'/\*(?![^*]*\*/)'
    matches = list(re.finditer(pattern, content))
    
    print(f"Found {len(matches)} potential unclosed comments")
    
    # Fix the most common unclosed comments by adding closing tags
    # Add closing comments before the next style tag or at the end of CSS sections
    
    # Fix 1: Add closing comment before the next style tag
    content = re.sub(r'/\*\s*\n\s*\*\s*Mozilla scrollbar styling\s*\n\s*\*/', 
                    '/*\n * Mozilla scrollbar styling\n */', content)
    
    # Fix 2: Add closing comment before the next style tag
    content = re.sub(r'/\*\s*\n\s*\*\s*Webkit scrollbar styling\s*\n\s*\*/', 
                    '/*\n * Webkit scrollbar styling\n */', content)
    
    # Fix 3: Add closing comment for any remaining unclosed comments
    # This is a more aggressive fix - add */ before </style> tags
    content = re.sub(r'([^*/])\n</style>', r'\1\n*/\n</style>', content)
    
    # Write the fixed content back
    with open('01-136212-057-10544098535-06062023-092056pm/LOAN_PRED (1)_fixed.html', 'w', encoding='utf-8') as f:
        f.write(content)
    
    print("Fixed HTML file saved as 'LOAN_PRED (1)_fixed.html'")

if __name__ == "__main__":
    fix_html_comments()

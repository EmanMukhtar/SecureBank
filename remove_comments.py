#!/usr/bin/env python3
"""
Script to remove all CSS comments from the LOAN_PRED HTML file
This will fix the unclosed comment issues
"""

import re

def remove_css_comments():
    # Read the HTML file
    with open('01-136212-057-10544098535-06062023-092056pm/LOAN_PRED (1).html', 'r', encoding='utf-8') as f:
        content = f.read()
    
    print("Original file size:", len(content), "characters")
    
    # Remove all CSS comments (/* ... */)
    # This regex matches /* followed by any characters (including newlines) until */
    # The (?s) flag makes . match newlines as well
    content = re.sub(r'/\*.*?\*/', '', content, flags=re.DOTALL)
    
    # Remove any remaining single-line comments that might be left
    content = re.sub(r'/\*[^*]*\*/', '', content)
    
    # Remove any standalone /* that don't have matching */
    content = re.sub(r'^\s*/\*\s*$', '', content, flags=re.MULTILINE)
    
    # Clean up any extra whitespace that might be left
    content = re.sub(r'\n\s*\n\s*\n', '\n\n', content)
    
    print("After removing comments:", len(content), "characters")
    
    # Write the cleaned content back
    with open('01-136212-057-10544098535-06062023-092056pm/LOAN_PRED (1)_clean.html', 'w', encoding='utf-8') as f:
        f.write(content)
    
    print("Cleaned HTML file saved as 'LOAN_PRED (1)_clean.html'")
    print("All CSS comments have been removed successfully!")

if __name__ == "__main__":
    remove_css_comments()


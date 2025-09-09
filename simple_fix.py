#!/usr/bin/env python3
"""
Simple script to fix unclosed CSS comments in the HTML file
"""

def fix_css_comments():
    # Read the original file
    with open('01-136212-057-10544098535-06062023-092056pm/LOAN_PRED (1).html', 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    # Fix specific unclosed comments
    fixed_lines = []
    i = 0
    while i < len(lines):
        line = lines[i]
        
        # Check for unclosed comments and add closing tags
        if line.strip() == '/*' and i + 1 < len(lines):
            # Look for the next comment or style tag to determine where to close
            j = i + 1
            while j < len(lines) and not lines[j].strip().startswith('/*') and not lines[j].strip().startswith('</style>'):
                j += 1
            
            # Add the current line
            fixed_lines.append(line)
            
            # Add the content between /* and the next comment or style tag
            for k in range(i + 1, j):
                fixed_lines.append(lines[k])
            
            # Add closing comment if we found a style tag
            if j < len(lines) and lines[j].strip().startswith('</style>'):
                fixed_lines.append(' */\n')
                fixed_lines.append(lines[j])
                i = j + 1
            else:
                # Add closing comment before the next /* or at the end
                if j < len(lines):
                    fixed_lines.append(' */\n')
                    fixed_lines.append(lines[j])
                    i = j + 1
                else:
                    fixed_lines.append(' */\n')
                    i = j
        else:
            fixed_lines.append(line)
            i += 1
    
    # Write the fixed content
    with open('01-136212-057-10544098535-06062023-092056pm/LOAN_PRED (1)_fixed.html', 'w', encoding='utf-8') as f:
        f.writelines(fixed_lines)
    
    print("Fixed HTML file created successfully!")

if __name__ == "__main__":
    fix_css_comments()

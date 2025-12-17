# Teams Task Extractor — One-Click Setup

A Python clipboard-to-clipboard action item extractor, with checkboxes and assignee grouping, from Teams transcripts.  
No files. No prompts. Just copy, run, paste!

---

### Example

#### Input clipboard (Teams transcript):

```
John Doe: Thanks everyone! Before we go, can someone update the spreadsheet?
Jane Smith: I will send out the updated presentation by tomorrow.
Action: Michael Brown to schedule a follow-up meeting next week.
```

#### Output clipboard (ready to paste):

```
Action Items from Teams Meeting

Jane Smith:
- [ ] Send out the updated presentation by tomorrow.

John Doe:
- [ ] Update the spreadsheet

Michael Brown:
- [ ] Schedule a follow-up meeting next week.
```

---

## ⭐ One-Click Setup Instructions

**1. Prerequisites**

- Windows with Python 3.6+ installed.
- (For corporate networks: [see SSL fix section](#ssl-error-troubleshooting))

---

**2. Installation**

1. **Double-click `setup.py`**

   - This does everything automatically:
     - Installs the needed Python packages (`pyperclip`, `winshell`, `pywin32`) if not present.
     - Downloads a custom icon.
     - Creates a **"Task Extractor"** shortcut on your Desktop that runs the clip-to-task tool with the custom icon (no terminal window).
     - Cleans up icon file.

2. **To use:**
   1. Copy any Teams/meeting transcript to your clipboard (`Ctrl+C`).
   2. Double-click the **Task Extractor** icon on your Desktop.
   3. Paste (`Ctrl+V`) wherever you want your beautiful to-do list!

---

## SSL Error Troubleshooting

If you receive SSL errors when installing dependencies:

1. Open your Python installation folder (e.g., `C:\Users\<You>\AppData\Local\Programs\Python\Python311\`)
2. Double-click `Install Certificates.command` or `Install Certificates.cmd`
3. Try running again.

If errors persist, contact IT for help installing/trusting your organization's root CA.

---

## Uninstall/Remove

- Just delete the Task Extractor shortcut and scripts. No registry changes are made.

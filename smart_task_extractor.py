import re
import pyperclip
from collections import defaultdict

def extract_tasks_from_text(text):
    # Expanded regexes, making them robust for natural meeting transcripts
    assignment_keywords = [
        r"Assign(?:ing|ed)? task[s]?:?", r"Task[s]?:?", r"Action Item[s]?:?", 
        r"Please ([a-zA-Z ,]+)", r"([a-zA-Z ,]+) to ([A-Za-z'][^,.\n]+)"
    ]
    # General task statement (eg: "Draft Q2 projection summary and mitigation recommendations by Friday (Alex)")
    bracket_assignment = r"- ([^–—]+?)[–—-]?\s*\(?[aA]ssign(?:ed)?(?: to)?\:?\s*(.*?)\)?$"
    bracket_alt_assignment = r"(.+?)\s*\(Assigned to:\s*([^)]+)\)"

    tasks = defaultdict(set)
    for line in text.splitlines():
        l = line.strip()
        if not l or l.startswith("---"):
            continue

        # New: bullet points in summary form, e.g. "- Do XYZ (Assigned to: Bob)"
        m = re.search(bracket_alt_assignment, l)
        if m:
            action, assignee = m.groups()
            tasks[assignee.strip()].add(action.strip().lstrip("-").capitalize())
            continue
        m = re.search(bracket_assignment, l)
        if m:
            action, assignee = m.groups()
            if assignee:
                tasks[assignee.strip()].add(action.strip().capitalize())
            continue

        # Look for explicit assignment with 'Task:' or 'Assign task:'
        for keyword in assignment_keywords[:2]:
            idx = l.lower().find(keyword.lower())
            if idx != -1:
                after = l[idx + len(keyword):].strip(" :-")
                # Expect pattern "<action> (assigned to: <name>)" or "<name> to <do>"
                m = re.match(r"([A-Za-z ]+) to ([^.]+)", after)
                if m:
                    assignee, action = m.groups()
                    tasks[assignee.strip()].add(action.strip().capitalize())
                    break
                m = re.match(r"([A-Za-z ]+): (.+)", after)
                if m:
                    assignee, action = m.groups()
                    tasks[assignee.strip()].add(action.strip().capitalize())
                    break
                # Loose fallback: just collect sentences
                if after:
                    tasks['Unassigned'].add(after[0].upper() + after[1:])
                    break

        # "Please do X" detection
        m = re.match(r"Please ([^,]+)", l)
        if m:
            action = m.group(1).strip().capitalize()
            tasks['All'].add(action)
            continue

        # Lines like "Bob, can you do X"
        m = re.match(r"([A-Za-z ]+), can you ([^.]+)", l, flags=re.IGNORECASE)
        if m:
            assignee, action = m.groups()
            tasks[assignee.strip()].add(action.strip().capitalize())
            continue

        # "Alice to do XYZ"
        m = re.match(r"([A-Za-z ]+) to ([^.]+)", l)
        if m:
            assignee, action = m.groups()
            # Avoid picking up date lines, e.g., "Sarah Johnson: Great. Here’s a quick summary of tasks:"
            if not action.lower().startswith("coordinate"):
                tasks[assignee.strip()].add(action.strip().capitalize())
                continue

        # Catch: "[Name]: I'll do X"
        m = re.match(r"^([A-Za-z ]+):.*(?:I'll|I will|I’ll) ([^.]+)", l)
        if m:
            assignee, action = m.groups()
            tasks[assignee.strip()].add(action.strip().capitalize())
            continue

        # Large summary blocks, e.g. "- Q2 projection summary & mitigation (Alex, Dec 19)"
        m = re.match(r"^[-*]\s*([^(\n,]+)[(（]([^)]+)", l)
        if m:
            # Get all names that look like names
            actiondesc, people = m.groups()
            found = re.findall(r"([A-Z][a-z]+)(?: & ([A-Z][a-z]+))?", people)
            for pair in found:
                for assignee in pair:
                    if assignee:
                        tasks[assignee.strip()].add(actiondesc.strip().capitalize())
            continue

    return tasks

def tasks_to_checkbox_text(tasks):
    lines = []
    lines.append("Action Items from Teams Meeting\n")
    for assignee in sorted(tasks.keys()):
        if not tasks[assignee]:
            continue
        lines.append(f"{assignee}:")
        for task in sorted(tasks[assignee]):
            lines.append(f"- [ ] {task}")
        lines.append("")
    return "\n".join(lines)

if __name__ == "__main__":
    # Get the transcript from clipboard
    transcript = pyperclip.paste()
    if not transcript.strip():
        print("Clipboard is empty! Copy your transcript text first.")
    else:
        tasks = extract_tasks_from_text(transcript)
        result = tasks_to_checkbox_text(tasks)
        pyperclip.copy(result)
        print("Tasks extracted and copied to your clipboard!")

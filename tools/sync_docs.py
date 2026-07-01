import os
import re

def sync_docs(progress_path, docs_path):
    if not os.path.exists(progress_path):
        print(f"Error: {progress_path} not found.")
        return
        
    with open(progress_path, 'r') as f:
        content = f.read()
        
    stages_done = re.findall(r'\[(.*?)\] DONE', content)
    
    expected_docs = []
    
    if "ARCHITECT" in stages_done:
        expected_docs.append("ARCHITECTURE.md")
    if "SCHEMA" in stages_done:
        expected_docs.extend(["API_SPEC.md", "DATABASE_SCHEMA.md"])
    if "WIREFRAME" in stages_done:
        expected_docs.append("DESIGN_SYSTEM.md")
    if "STACKPICK" in stages_done:
        expected_docs.append("TECH_STACK.md")
    if "SCAFFOLD" in stages_done:
        expected_docs.append("SETUP_INSTRUCTIONS.md")
    if "DEPLOY" in stages_done:
        expected_docs.append("DEPLOYMENT.md")
    if "SUSTAIN" in stages_done:
        expected_docs.append("MAINTENANCE.md")
        
    if not expected_docs:
        print("No expected documentation files based on current progress.")
        return
        
    print(f"Checking {len(expected_docs)} document files in {docs_path}...")
    missing_docs = []
    
    for doc in expected_docs:
        doc_file = os.path.join(docs_path, doc)
        if not os.path.exists(doc_file):
            missing_docs.append(doc)
            
    if missing_docs:
        print("\nWARNING! The following documentation files are missing even though their stage is marked as DONE:")
        for doc in missing_docs:
            print(f"- {doc}")
    else:
        print("\nAll expected documentation files are synced with PROGRESS.md!")

if __name__ == "__main__":
    docs_dir = "docs"
    prog_path = ".stacksoup/PROGRESS.md"
    
    if not os.path.exists(prog_path):
        prog_path = "skill/PROGRESS.md"
        
    sync_docs(prog_path, docs_dir)

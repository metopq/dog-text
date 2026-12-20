import os
LINE='URGENT: the cat is sitting in MY sunbeam wearing total innocence, and I need you home immediately to witness this crime.'
out=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
os.makedirs(out,exist_ok=True)
open(os.path.join(out,"entry.txt"),"w").write(LINE+"\n")
print(LINE)

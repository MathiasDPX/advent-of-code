# python download_inputs.py 2026 session_cookie

from glob import glob
import requests
import sys
import os

if len(sys.argv) != 3:
    print("Incorrect args")
    print(f"=> python {sys.argv[0]} [year] [session_cookie]")
    exit()

SESSION = sys.argv[2]
YEAR = int(sys.argv[1])

headers = {
    "Cookie": f"session={SESSION}"
}


for path in glob(os.path.join(str(YEAR), "[0-2][0-9]")):
    day = os.path.basename(path)
    if not day.isdigit():
        continue
    
    day = int(day)
    
    r = requests.get(f"https://adventofcode.com/{YEAR}/day/{day}/input", headers=headers)
    
    if r.status_code != 200:
        print(f"{YEAR}/{day:02d} skipped (status code {r.status_code})")
        continue
    else:
        print(f"{YEAR}/{day:02d} downloaded")
        
    input_path = os.path.join(path, "input.txt")
    
    with open(input_path, 'wb+') as f:
        f.write(r.content)
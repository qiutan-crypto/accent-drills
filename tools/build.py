# Rebuild drills.js from tools/drills/*.json
import json, glob, os
here = os.path.dirname(os.path.abspath(__file__))
d = [json.load(open(f)) for f in sorted(glob.glob(os.path.join(here, 'drills', '*.json')))]
open(os.path.join(here, '..', 'drills.js'), 'w').write('const DRILLS=' + json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('},{', '},\n{') + ';\n')
print(len(d), 'drills')

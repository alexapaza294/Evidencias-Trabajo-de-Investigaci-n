import hashlib,sys
from pathlib import Path
base=Path(sys.argv[1])
output=base/'MANIFEST.sha256'
paths=sorted(p for p in base.rglob('*') if p.is_file() and p!=output)
output.write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(base).as_posix()+'\n' for p in paths))

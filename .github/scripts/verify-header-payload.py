"""Verify actual installed user-space header bytes before exact CVE metadata VEX."""
import hashlib,json,sys
from pathlib import Path
def verify(text,package):
 rows=[line.split('\t',3) for line in text.splitlines()]
 if not rows or rows[0]!=['package','linux-libc-dev:amd64',package['version']]:raise ValueError('Header identity drift')
 owned={}
 for row in rows[1:]:
  if len(row)!=4 or row[0]!='file' or row[1] in owned:raise ValueError('Missing/duplicate payload')
  _,path,sha,magic=row
  if len(magic)!=8 or any(c not in '0123456789abcdef' for c in magic):raise ValueError('Missing or invalid file prefix')
  if magic=='7f454c46' or not (path.startswith('/usr/include/') and path.endswith('.h') or path in ['/usr/share/doc/linux-libc-dev/copyright','/usr/share/doc/linux-libc-dev/changelog.Debian.gz']):raise ValueError('Executable/non-header payload')
  if len(sha)!=64 or any(c not in '0123456789abcdef' for c in sha):raise ValueError('Invalid file identity')
  owned[path]=sha
 digest=hashlib.sha256(''.join(p+'\t'+owned[p]+'\n' for p in sorted(owned)).encode()).hexdigest()
 if len(owned)!=package['ownedFileCount'] or digest!=package['ownedFilesSHA256']:raise ValueError('Installed bytes differ from official Canonical package')
 return {'package':'linux-libc-dev','version':package['version'],'ownedFileCount':len(owned),'ownedFilesSha256':digest,'elfCount':0,'scope':'builder-only; no host-kernel claim'}
if __name__=='__main__':
 p=json.loads((Path(__file__).resolve().parents[2]/'security/linux-libc-dev-review.json').read_bytes())['package']
 print(json.dumps(verify(sys.stdin.read(),p)))

#!/usr/bin/env python3
"""Check tracked files for local configuration and common private literals."""
from pathlib import Path
import subprocess,re,sys,ipaddress
root=Path(__file__).resolve().parents[1]
files=subprocess.check_output(['git','ls-files','-z'],cwd=root).split(b'\0')
bad=[]
for raw in files:
 if not raw:continue
 name=raw.decode('utf-8');p=root/name
 if p.name in ('credentials.h','device_config.h','secrets.h','MACs.txt') or p.suffix in ('.pem','.key') or p.name=='.env':bad.append((name,'private file'));continue
 if name=='tools/check_privacy.py':continue
 if not p.is_file():continue
 s=p.read_text(encoding='utf-8',errors='replace')
 macs=re.findall(r'(?i)(?:[0-9a-f]{2}:){5}[0-9a-f]{2}|\{\s*0x[0-9a-f]{1,2}(?:\s*,\s*0x[0-9a-f]{1,2}){5}\s*\}',s)
 for mac in macs:
  if mac.startswith('{'):ok=all(int(v,16)==0 for v in re.findall(r'0x[0-9a-fA-F]+',mac))
  else:ok=mac.lower() in ('00:00:00:00:00:00','ff:ff:ff:ff:ff:ff')
  if not ok:bad.append((name,'device MAC'))
 for field,value in re.findall(r'(?i)\b(mySSID|myPASSWORD|myOTAPASSWORD|api_key|appkey|auth_token)\s*(?:=|\s)\s*"([^"\r\n]*)"',s):
  if value:bad.append((name,'credential literal'))
 if re.search(r'(?:gh[pousr]_[A-Za-z0-9_]{20,}|github_pat_[A-Za-z0-9_]{30,}|-----BEGIN [A-Z ]*PRIVATE KEY-----)',s):bad.append((name,'key/token'))
 if re.search(r'[CD]:[/\\]Users[/\\]',s):bad.append((name,'personal filesystem path'))
 for ip in re.findall(r'(?<![\w.])(?:\d{1,3}\.){3}\d{1,3}(?![\w.])',s):
  try:ipaddress.ip_address(ip)
  except ValueError:continue
  if ip not in ('0.0.0.0','127.0.0.1'):bad.append((name,'IP address literal'))
for name,kind in sorted(set(bad)):print(name+': '+kind)
print('Privacy check: '+('FAILED' if bad else 'OK'))
sys.exit(bool(bad))

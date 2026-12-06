import subprocess,re,json,glob,os,sys
out={}
for p in sorted(glob.glob('/home/user/pdfs/*.pdf')):
  fid=os.path.basename(p)[:-4]
  info=subprocess.run(['pdfinfo',p],capture_output=True,text=True).stdout
  pages=int(re.search(r'Pages:\s+(\d+)',info).group(1))
  t='/home/user/txt/'+fid+'.txt'
  subprocess.run(['pdftotext','-layout',p,t])
  txt=open(t,errors='ignore').read()
  pg=txt.split('\f')
  chars=len(re.sub(r'\s','',txt))
  first=' '.join(pg[:2])
  dois=re.findall(r'10\.\d{4,9}/[^\s\)\]\|,;]+',first)
  figs=set(re.findall(r'(?im)^\s*(?:fig(?:ure|ura)?\.?|FIGURE|FIGURA)\s*(\d+)[\.:\s|]',txt))
  tabs=set(re.findall(r'(?im)^\s*(?:table|tabela|TABLE|TABELA|tab\.)\s*(\d+)[\.:\s|]',txt))
  boxes=set(re.findall(r'(?im)^\s*box\s*(\d+)',txt))
  eq=len(re.findall(r'[=]\s*[^=\n]{0,40}(?:σ|Σ|∑|β|λ|h2|h²|\^2|²)',txt))
  lic=[k for k in ['CC BY','Creative Commons','open access','Open Access'] if k in txt]
  nimg=subprocess.run(['pdfimages','-list',p],capture_output=True,text=True).stdout.count('\n')-2
  out[fid]=dict(pages=pages,chars=chars,cpp=round(chars/max(pages,1)),dois=list(dict.fromkeys(dois))[:3],figs=len(figs),tabs=len(tabs),boxes=len(boxes),eqhint=eq,lic=lic,imgs=max(nimg,0))
json.dump(out,open(sys.argv[1],'w'),indent=1)

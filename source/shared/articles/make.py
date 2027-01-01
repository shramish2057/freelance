# python3 make.py <article.md> <slug> : turns a Markdown article into the HTML that build.mjs puts on the website
import sys,re,subprocess,os
src,slug=sys.argv[1:];here=os.path.dirname(os.path.abspath(__file__));base=os.path.dirname(os.path.abspath(src))
t=open(src).read().split('\n',1)[1]
h=subprocess.run(['pandoc','-f','gfm-smart','-t','html','--syntax-highlighting=pygments'],input=t,capture_output=True,text=True)
if h.returncode:h=subprocess.run(['pandoc','-f','gfm','-t','html'],input=t,capture_output=True,text=True,check=True)
h=h.stdout;n=[0]
def fig(m):
    n[0]+=1;alt=re.search(r'alt="([^"]*)"',m[0])[1];s=open(os.path.join(base,re.search(r'src="([^"]*)"',m[0])[1])).read()
    s=re.sub(r'<title>.*?</title>','',s).replace('#111111','#0f2a4b').replace('#c8102e','#0e6ed0').replace('#595959','#3d5470').replace('#eeeeee','#e0eefe').replace('#f0f0f0','#e0eefe')
    s=re.sub(r'font-family="[^"]*"','font-family="Archivo,Arial,sans-serif"',s).replace('id="a"',f'id="m{n[0]}"').replace('url(#a)',f'url(#m{n[0]})')
    return '<figure>'+s.replace('role="img"',f'role="img" aria-label="{alt}"',1)+'</figure>'
h=re.sub(r'<p><img [^>]*></p>|<figure>.*?</figure>|<img [^>]*>',fig,h,flags=re.S)
assert n[0]==3,n
h=re.sub(r'<pre','<pre tabindex="0"',h)
open(f'{here}/{slug}.html','w').write(h);print(len(h),n)

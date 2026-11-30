from flask import Flask,request,render_template_string
import ast, os
from pathlib import Path
app=Flask(__name__)
def analyze(path):
 root=Path(path); files=list(root.rglob('*')) if root.exists() else []
 py=[p for p in files if p.is_file() and p.suffix=='.py']; funcs=classes=lines=0; errors=[]
 for p in py:
  try:
   txt=p.read_text(encoding='utf-8',errors='ignore'); lines+=len(txt.splitlines()); tree=ast.parse(txt)
   funcs+=sum(isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) for n in ast.walk(tree)); classes+=sum(isinstance(n,ast.ClassDef) for n in ast.walk(tree))
  except Exception as e: errors.append(p.name)
 readme=any(p.name.lower().startswith('readme') for p in files)
 score=min(100,25+(20 if readme else 0)+min(25,len(py)*5)+min(30,(funcs+classes)*2))
 return {'files':len([p for p in files if p.is_file()]),'python':len(py),'lines':lines,'functions':funcs,'classes':classes,'readme':readme,'score':score,'summary':f'This repository contains {len(py)} Python files with {funcs} functions and {classes} classes.'}
HTML='''<title>RepoLens AI</title><style>body{font:16px system-ui;max-width:850px;margin:50px auto;background:#10131a;color:#eee}input{width:75%;padding:12px}button{padding:12px}.card{background:#1c2230;padding:22px;border-radius:14px;margin-top:20px}</style><h1>🔎 RepoLens AI</h1><p>Explainable static intelligence for local Python repositories.</p><form method=post><input name=path placeholder="Absolute path to repository" required><button>Inspect</button></form>{% if x %}<div class=card><h2>Repository health: {{x.score}}/100</h2><p>{{x.summary}}</p><p>Files: {{x.files}} · Python: {{x.python}} · LOC: {{x.lines}} · Functions: {{x.functions}} · Classes: {{x.classes}}</p><p>README: {{'Yes' if x.readme else 'Missing'}}</p></div>{% endif %}'''
@app.route('/',methods=['GET','POST'])
def home(): return render_template_string(HTML,x=analyze(request.form['path']) if request.method=='POST' else None)
if __name__=='__main__': app.run(port=5001,debug=True)

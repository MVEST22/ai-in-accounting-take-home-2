import argparse,re,sys
if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8", errors="replace")
from pathlib import Path
import torch,tiktoken
from model import TinyLM,generate
p=Path(__file__).resolve().parent
parser=argparse.ArgumentParser();parser.add_argument('mode',choices=['sky','corpus']);args=parser.parse_args()
torch.set_num_threads(2)
enc=tiktoken.get_encoding('o200k_base');ck=torch.load(p/'results/model_checkpoint.pt',map_location='cpu',weights_only=True)
model=TinyLM(**ck['config']);model.load_state_dict(ck['state_dict']);model.eval();vocab=ck['vocab'];known=set(vocab)
def supported(s):
    ids=enc.encode_ordinary(s);return bool(ids) and all(t in known for t in ids)
if args.mode=='sky':
    prompt='The sky is';sentence=None
    if not supported(prompt):
        msg='Cannot generate: prompt contains tokens missing from the trained vocabulary. Run corpus mode instead.'
        (p/'results/sky_completions.txt').write_text(msg+'\n',encoding='utf-8');print(msg);raise SystemExit(0)
else:
    corpus=(p/'fineweb_corpus.txt').read_text(encoding='utf-8');sentence=prompt=None
    for m in re.finditer(r'(?:^|(?<=[.!?])\s+)([^.!?]{12,220}[.!?])(?=\s|$)',corpus):
        s=m.group(1);words=s.split()
        if len(words)<5:continue
        candidate=' '.join(words[:3])
        if s.startswith(candidate) and supported(candidate):sentence,prompt=s,candidate;break
    if prompt is None:raise ValueError('No suitable exact corpus sentence found')
with (p/'results'/f'{args.mode}_completions.txt').open('w',encoding='utf-8') as f:
    if sentence:f.write(f'Original sentence: {sentence}\n')
    f.write(f'Prompt: {prompt}\n\n')
    for i in range(100):
        result=generate(model,enc,vocab,prompt,1000+i,count=32)
        f.write(f'{i+1:03d}. {result}\n');print(f'{i+1:03d}. {result}',flush=True)

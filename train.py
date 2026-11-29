import argparse, csv, re, time, os
from pathlib import Path
import torch, tiktoken
from torch.nn import functional as F
from model import TinyLM,generate
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

p=Path(__file__).resolve().parent
parser=argparse.ArgumentParser();parser.add_argument('--seconds',type=float,default=60);args=parser.parse_args()
import sys
if hasattr(sys.stdout, 'reconfigure'): sys.stdout.reconfigure(encoding='utf-8', errors='replace')
torch.set_num_threads(min(4,os.cpu_count() or 1));torch.manual_seed(42)
enc=tiktoken.get_encoding('o200k_base')
corpus=(p/'fineweb_corpus.txt').read_text(encoding='utf-8')
ids=enc.encode_ordinary(corpus)
try: supplied=[int(i) for i in re.findall(r'\d+', (p/'fineweb_tokens.txt').read_text(encoding='utf-8'))]
except FileNotFoundError: supplied=[]
if supplied!=ids:
    print('Token IDs differ or are missing; regenerating from corpus.')
    (p/'fineweb_tokens.original.txt').write_bytes((p/'fineweb_tokens.txt').read_bytes()) if (p/'fineweb_tokens.txt').exists() and not (p/'fineweb_tokens.original.txt').exists() else None
    (p/'fineweb_tokens.txt').write_text(' '.join(map(str,ids)),encoding='utf-8')
else: print('Token IDs match corpus.')
vocab=sorted(set(ids));lookup={v:i for i,v in enumerate(vocab)}
data=torch.tensor([lookup[i] for i in ids]); context=min(64,len(data)-1)
if context<8: raise ValueError('Corpus is too short')
config=dict(vocab=len(vocab),context=context,dim=64,heads=4,layers=2)
model=TinyLM(**config); opt=torch.optim.AdamW(model.parameters(),lr=0.003)
prompt=None
for m in re.finditer(r'\S+(?:\s+\S+){2}',corpus):
    s=m.group(); t=enc.encode_ordinary(s)
    if t and all(i in lookup for i in t): prompt=s;break
if prompt is None: prompt=enc.decode(ids[:1])
output=p/'results';output.mkdir(exist_ok=True)
rows=[];step=0;train_seconds=0.0
with (output/'generated_samples.txt').open('w',encoding='utf-8') as samples, (output/'training_log.csv').open('w',encoding='utf-8',newline='') as log:
    writer=csv.writer(log);writer.writerow(['step','loss','elapsed_seconds','tokens_per_second'])
    def sample(label):
        print('\n'+label,flush=True)
        result=generate(model,enc,vocab,prompt,1234,stream=True)
        samples.write(f'{label}\n{result}\n\n');samples.flush()
    sample('Before training')
    print('step | loss | elapsed time | tokens/second',flush=True)
    while train_seconds<args.seconds:
        start=time.perf_counter();batch=8
        starts=torch.randint(0,len(data)-context,(batch,))
        offsets=starts[:,None]+torch.arange(context+1)
        seq=data[offsets];x,y=seq[:,:-1],seq[:,1:]
        logits=model(x);loss=F.cross_entropy(logits.reshape(-1,len(vocab)),y.reshape(-1))
        opt.zero_grad();loss.backward();torch.nn.utils.clip_grad_norm_(model.parameters(),1.0);opt.step()
        train_seconds+=time.perf_counter()-start;step+=1
        row=(step,loss.item(),train_seconds,step*batch*context/train_seconds);rows.append(row);writer.writerow(row);log.flush()
        print(f'{step} | {row[1]:.4f} | {row[2]:.2f}s | {row[3]:.1f}',flush=True)
        if step%20==0: sample(f'After update {step}')
    sample(f'Final after {step} updates')
torch.save({'config':config,'state_dict':model.state_dict(),'vocab':vocab,'prompt':prompt},output/'model_checkpoint.pt')
plt.plot([r[0] for r in rows],[r[1] for r in rows]);plt.xlabel('Update');plt.ylabel('Training loss');plt.title('Tiny causal transformer – CPU training');plt.tight_layout();plt.savefig(output/'loss_plot.png',dpi=160);plt.close()
print(f'Saved results in {output}')

import torch
from torch import nn
import codecs

class TinyLM(nn.Module):
    def __init__(self, vocab, context=64, dim=64, heads=4, layers=2):
        super().__init__()
        self.context=context
        self.emb=nn.Embedding(vocab,dim)
        self.pos=nn.Embedding(context,dim)
        self.blocks=nn.TransformerEncoder(nn.TransformerEncoderLayer(dim,heads,dim*2,dropout=0,batch_first=True),layers,enable_nested_tensor=False)
        self.norm=nn.LayerNorm(dim)
        self.out=nn.Linear(dim,vocab,bias=False)
    def forward(self,x):
        t=x.shape[1]
        h=self.emb(x)+self.pos(torch.arange(t,device=x.device))
        mask=torch.ones(t,t,device=x.device,dtype=torch.bool).triu(1)
        return self.out(self.norm(self.blocks(h,mask=mask)))

@torch.no_grad()
def generate(model, enc, vocab, prompt, seed, count=40, stream=False):
    lookup={v:i for i,v in enumerate(vocab)}
    ids=enc.encode_ordinary(prompt)
    if not ids or any(i not in lookup for i in ids): raise ValueError('Prompt contains tokens outside training vocabulary')
    x=torch.tensor([[lookup[i] for i in ids]])
    rng=torch.Generator().manual_seed(seed)
    decoder=codecs.getincrementaldecoder('utf-8')(errors='replace')
    parts=[]
    was_training=model.training
    model.eval()
    if stream: print(prompt,end='',flush=True)
    for _ in range(count):
        logits=model(x[:,-model.context:])[0,-1]
        values,indices=torch.topk(logits,min(40,len(vocab)))
        j=indices[torch.multinomial(torch.softmax(values/0.9,dim=0),1,generator=rng)].item()
        x=torch.cat((x,torch.tensor([[j]])),dim=1)
        piece=decoder.decode(enc.decode_single_token_bytes(vocab[j]))
        parts.append(piece)
        if stream: print(piece,end='',flush=True)
    tail=decoder.decode(b'',final=True)
    parts.append(tail)
    if stream: print(tail,flush=True)
    model.train(was_training)
    return prompt+''.join(parts)

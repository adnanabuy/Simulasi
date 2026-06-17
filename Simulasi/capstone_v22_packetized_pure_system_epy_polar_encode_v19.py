import numpy as np
from gnuradio import gr

def polar_transform(u):
    x=u.copy().astype(np.uint8)
    N=len(x); stage=1
    while stage<N:
        step=stage*2
        for i in range(0,N,step):
            for j in range(stage):
                x[i+j] ^= x[i+j+stage]
        stage*=2
    return x

class blk(gr.sync_block):
    def __init__(self,info_len=24,polar_n=32):
        self.info_len=int(info_len); self.polar_n=int(polar_n)
        self.info_idx=np.arange(self.polar_n-self.info_len,self.polar_n,dtype=np.int32)
        gr.sync_block.__init__(self,name='polar_encode_v19',in_sig=[(np.uint8,self.info_len)],out_sig=[(np.uint8,self.polar_n)])
    def work(self,input_items,output_items):
        x=input_items[0].astype(np.uint8) & 1; y=output_items[0]
        for i,row in enumerate(x):
            u=np.zeros(self.polar_n,dtype=np.uint8)
            u[self.info_idx]=row
            y[i,:]=polar_transform(u)
        return len(y)

import numpy as np
from gnuradio import gr
class blk(gr.sync_block):
    def __init__(self,polar_n=32,tx_bits=48):
        self.polar_n=int(polar_n); self.tx_bits=int(tx_bits)
        gr.sync_block.__init__(self,name='unpad48_v19',in_sig=[(np.uint8,self.tx_bits)],out_sig=[(np.uint8,self.polar_n)])
    def work(self,input_items,output_items):
        x=input_items[0].astype(np.uint8)&1; y=output_items[0]
        y[:]=x[:,:self.polar_n]
        return len(y)

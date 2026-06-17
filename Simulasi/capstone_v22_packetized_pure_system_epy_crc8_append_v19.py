import numpy as np
from gnuradio import gr

def crc8_from_bits(bits):
    crc=0
    byte=0; count=0
    for b in bits:
        byte=((byte<<1)|int(b)) & 0xFF
        count+=1
        if count==8:
            crc ^= byte
            for _ in range(8):
                if crc & 0x80:
                    crc=((crc<<1)^0x07) & 0xFF
                else:
                    crc=(crc<<1) & 0xFF
            byte=0; count=0
    if count:
        byte=(byte << (8-count)) & 0xFF
        crc ^= byte
        for _ in range(8):
            if crc & 0x80:
                crc=((crc<<1)^0x07) & 0xFF
            else:
                crc=(crc<<1) & 0xFF
    return crc

class blk(gr.sync_block):
    def __init__(self,payload_len=16,crc_len=8):
        self.payload_len=int(payload_len); self.crc_len=int(crc_len)
        gr.sync_block.__init__(self,name='crc8_append_v19',in_sig=[(np.uint8,self.payload_len)],out_sig=[(np.uint8,self.payload_len+self.crc_len)])
    def work(self,input_items,output_items):
        x=input_items[0].astype(np.uint8) & 1; y=output_items[0]
        for i,row in enumerate(x):
            crc=crc8_from_bits(row.tolist())
            crc_bits=np.array([(crc>>(7-k)) & 1 for k in range(8)],dtype=np.uint8)
            y[i,:self.payload_len]=row
            y[i,self.payload_len:]=crc_bits
        return len(y)

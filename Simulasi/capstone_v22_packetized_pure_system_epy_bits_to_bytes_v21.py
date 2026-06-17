import numpy as np
from gnuradio import gr

class blk(gr.decim_block):
    def __init__(self):
        gr.decim_block.__init__(self, name='bits_to_bytes_v21', in_sig=[np.uint8], out_sig=[np.uint8], decim=8)
    def work(self, input_items, output_items):
        x = input_items[0].astype(np.uint8) & 1
        y = output_items[0]
        nbytes = min(len(y), len(x)//8)
        if nbytes <= 0:
            return 0
        bits = x[:8*nbytes].reshape(nbytes, 8)
        vals = np.packbits(bits, axis=1, bitorder='big').reshape(-1).astype(np.uint8)
        y[:nbytes] = vals
        return nbytes

import numpy as np
from gnuradio import gr

class blk(gr.sync_block):
    def __init__(self, n_bits=16):
        self.n_bits = int(n_bits)
        gr.sync_block.__init__(self, name='payload_activity_v19_9', in_sig=[(np.uint8, self.n_bits)], out_sig=[np.float32])

    def work(self, input_items, output_items):
        x = input_items[0].astype(np.uint8) & 1
        y = output_items[0]
        n = min(len(x), len(y))
        for i in range(n):
            row = x[i]
            # Combine density and transition rate to keep the monitor visually alive
            density = float(np.mean(row))
            if len(row) > 1:
                trans = float(np.mean(np.abs(np.diff(row.astype(np.float32)))))
            else:
                trans = 0.0
            y[i] = (2.0 * density - 1.0) + 0.5 * trans
        return n

import numpy as np
from gnuradio import gr

def crc8_from_bits(bits):
    crc = 0
    byte = 0
    count = 0
    for b in bits:
        byte = ((byte << 1) | int(b)) & 0xFF
        count += 1
        if count == 8:
            crc ^= byte
            for _ in range(8):
                if crc & 0x80:
                    crc = ((crc << 1) ^ 0x07) & 0xFF
                else:
                    crc = (crc << 1) & 0xFF
            byte = 0
            count = 0
    if count:
        byte = (byte << (8 - count)) & 0xFF
        crc ^= byte
        for _ in range(8):
            if crc & 0x80:
                crc = ((crc << 1) ^ 0x07) & 0xFF
            else:
                crc = (crc << 1) & 0xFF
    return crc

class blk(gr.sync_block):
    def __init__(self, payload_len=16, crc_len=8):
        self.payload_len = int(payload_len)
        self.crc_len = int(crc_len)
        gr.sync_block.__init__(
            self,
            name='crc8_check_v19_1',
            in_sig=[(np.uint8, self.payload_len + self.crc_len)],
            out_sig=[(np.uint8, self.payload_len), np.float32],
        )

    def work(self, input_items, output_items):
        x = input_items[0].astype(np.uint8) & 1
        y = output_items[0]
        z = output_items[1]
        n = min(len(x), len(y), len(z))
        for i in range(n):
            row = x[i]
            payload = row[:self.payload_len]
            crc_bits = row[self.payload_len:self.payload_len + self.crc_len]
            crc_rx = 0
            for b in crc_bits:
                crc_rx = ((crc_rx << 1) | int(b)) & 0xFF
            crc_calc = crc8_from_bits(payload.tolist())
            y[i, :] = payload
            z[i] = 1.0 if crc_calc == crc_rx else 0.0
        return n

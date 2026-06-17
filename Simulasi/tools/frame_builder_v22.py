import numpy as np
from gnuradio import gr

# Packetized framing helper for V22
# Input: stream/vector payload bits of length payload_len (default 16)
# Output: vector length payload_len containing:
#   frame 0: sync word (16 bits)
#   frame 1: file length msw (16 bits)
#   frame 2: file length lsw (16 bits)
#   frame 3+: payload frames (16 bits each)
# This helper is intended for EPB insertion in front of crc/polar blocks.

class blk(gr.sync_block):
    def __init__(self, payload_len=16, file_len_bytes=0, sync_word=43605):
        self.payload_len = int(payload_len)
        self.file_len_bytes = int(file_len_bytes)
        self.sync_word = int(sync_word) & 0xFFFF
        self.frame_idx = 0
        self.header_frames = [self._word_to_bits(self.sync_word),
                              self._word_to_bits((self.file_len_bytes >> 16) & 0xFFFF),
                              self._word_to_bits(self.file_len_bytes & 0xFFFF)]
        gr.sync_block.__init__(self,
            name='frame_builder_v22',
            in_sig=[np.uint8],
            out_sig=[(np.uint8, self.payload_len)])

    def _word_to_bits(self, word):
        return np.array([(word >> (15-k)) & 1 for k in range(16)], dtype=np.uint8)

    def work(self, input_items, output_items):
        x = input_items[0].astype(np.uint8) & 1
        y = output_items[0]
        n = len(y)
        payload_ptr = 0
        for i in range(n):
            if self.frame_idx < len(self.header_frames):
                y[i, :] = self.header_frames[self.frame_idx]
            else:
                chunk = np.zeros(self.payload_len, dtype=np.uint8)
                remaining = len(x) - payload_ptr
                take = min(self.payload_len, max(0, remaining))
                if take > 0:
                    chunk[:take] = x[payload_ptr:payload_ptr+take]
                    payload_ptr += take
                y[i, :] = chunk
            self.frame_idx += 1
        return payload_ptr
